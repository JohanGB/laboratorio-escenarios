"""Caso 2 (M5): una canasta de pagos futuros en varias divisas. Compara estrategias; no recomienda.

Estrategias, todas con los mismos montos y la misma fecha límite (n meses):
- comprar todo hoy: costo cierto;
- cuotas: n compras mensuales iguales, de hoy + 1 mes a hoy + n meses (la última, el día del pago);
- mixto: X % hoy y el resto en esas mismas cuotas, X ∈ {25, 50, 75};
- contrato a plazo (*forward*): costo cierto = nivel de hoy × (1 + prima anual)^(n/12). La prima por
  paridad necesita las tasas de cada país, que no están en los datos: es un supuesto ilustrativo.

Una sola variable aleatoria: con los montos fijos, el costo de cualquier mezcla es
X·(costo hoy) + (1 − X)·(costo en cuotas). Por eso basta la distribución del costo en cuotas, y
la página web puede recalcular cualquier presupuesto y cualquier X sin las trayectorias.

Tres variantes, siempre juntas (`VARIANTES`):
- ventanas: movimientos reales de todas las divisas en la misma ventana histórica;
- motor: motor conjunto filtrado (`bootstrap_est_filtrado`, el principal de M3);
- sensibilidad: motor conjunto sin filtrar (`bootstrap_est`).
El prompt pedía «motor conjunto» y «motor conjunto solo flotación»: son lo mismo, porque el motor
conjunto ya solo usa la muestra común en flotación (conjunto.py, punto 5). La tercera cifra es
entonces la sensibilidad prerregistrada (docs/decisiones.md).

Divisas y montos salen del registro de supuestos (`pagos.monto.<divisa>`), no de una lista en el código.
"""
from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd

from ...backtest.final import MOTOR_CASO, MOTOR_SENSIBILIDAD
from ..cifras import Cifra, Reporte, formatear
from ..conjunto import SEMILLA, TRAYECTORIAS, muestra_comun, niveles_factores, simular_conjunto, vistas_divisas
from ..evidencia import AVISO
from ..ficha import (Ficha, construir_ficha, exigir_arbol_limpio, hash_contenido, registrar,
                     reproducir as reproducir_ficha)
from ..historica import _asof_pos, desplazar_meses, pasos_por_compra
from ..plan import PlanCompra
from ..respaldo_divisas import ARCHIVO as ARCHIVO_RESPALDO, RUTA as RUTA_RESPALDO
from ..supuestos import ConjuntoSupuestos, Registro

CASO = "pagos_multidivisa"
VARIANTES = ("ventanas", "motor", "sensibilidad")
NOMBRE = {"ventanas": "Ventanas históricas", "motor": "Motor conjunto (principal)",
          "sensibilidad": "Motor conjunto sin filtrar (sensibilidad)"}
MOTORES = {"motor": MOTOR_CASO, "sensibilidad": MOTOR_SENSIBILIDAD}
MEZCLAS = (0, 25, 50, 75)                       # % comprado hoy; 0 = todo en cuotas
SIN_RESPALDO = "sin respaldo fuera de muestra"
FIGURA = "pagos_multidivisa.png"
ORIGEN_ILUSTRATIVO = "ILUSTRATIVO (definido para el laboratorio)"
MONTOS = {"EUR": 4000, "CNY": 20000, "USD": 3000}
_META = ("Valor ILUSTRATIVO; reemplazar por los pagos reales antes de usar los resultados.")
_PRIMA = ("Valor ILUSTRATIVO y redondo. La paridad de tasas pide la tasa de cada país, que no está en los datos "
          "del laboratorio. {}")
FIJOS = [
    *[(f"pagos.monto.{d.lower()}", v, d, _META) for d, v in MONTOS.items()],
    ("pagos.meses", 6, "meses", _META),
    ("pagos.presupuesto_margen_pct", 5, "%", _META),
    ("pagos.tolerancia_pct", 10, "%", "Valor ILUSTRATIVO: probabilidad máxima aceptable de superar el presupuesto."),
    ("pagos.prima_forward.usd", 8.5, "% efectivo anual", _PRIMA.format(
        "Orden de magnitud: tasa de política de Colombia (12,5 % en data/sello/politica_banrep.json) menos fed "
        "funds (3,88 % en data/raw).")),
    ("pagos.prima_forward.eur", 10, "% efectivo anual", _PRIMA.format("Se puso por encima de la del dólar, sin medirla.")),
    ("pagos.prima_forward.cny", 10, "% efectivo anual", _PRIMA.format("Se puso por encima de la del dólar, sin medirla.")),
]


# --- datos ---------------------------------------------------------------------------------------
class DatosDivisas:
    """divisas.csv (cruces X/COP) con su hash y los archivos crudos de los que sale."""

    def __init__(self, procesado: str | Path = "data/processed", raw: str | Path = "data/raw"):
        self.ruta, self.raw = Path(procesado) / "divisas.csv", Path(raw)
        self.vistas = vistas_divisas(pd.read_csv(self.ruta))
        self.hash = hash_contenido(self.ruta)

    def archivos(self) -> dict[str, Path]:
        crudos = [*self.raw.glob("trm_superfinanciera_*.csv"), *self.raw.glob("???_fred_*.csv")]
        return {"processed/divisas.csv": self.ruta} | {f"raw/{p.name}": p for p in sorted(crudos)}


def cargar_respaldo(raiz: str | Path) -> tuple[dict, str]:
    ruta = Path(raiz) / RUTA_RESPALDO
    return json.loads(ruta.read_text(encoding="utf-8")), hash_contenido(ruta)


# --- costos (funciones puras) --------------------------------------------------------------------
def costo_cuotas(montos: np.ndarray, nivel0: np.ndarray, razones: np.ndarray) -> np.ndarray:
    """Costo en COP de comprar cada monto en cuotas iguales. razones: (escenarios, cuotas, divisas) = X_k/X_0."""
    return (razones.mean(axis=1) * (montos * nivel0)[None, :]).sum(axis=1)


def mezclar(costo_hoy: float, cuotas: np.ndarray, x: float) -> np.ndarray:
    """Costo de comprar la fracción x hoy y el resto en cuotas."""
    return x * costo_hoy + (1 - x) * np.asarray(cuotas, float)


def costo_forward(montos: np.ndarray, nivel0: np.ndarray, prima_pct: np.ndarray, meses: int) -> float:
    return float((montos * nivel0 * (1 + prima_pct / 100) ** (meses / 12)).sum())


def veredicto(probs, tolerancia_pct: float) -> str:
    """¿Cumple P(superar) ≤ tolerancia? Dice con cuántos métodos cuando no coinciden."""
    ok, n = sum(p <= tolerancia_pct for p in probs), len(probs)
    if n == 1:
        return "cumple" if ok else "no cumple"
    if ok == n:
        return "cumple con los tres métodos"
    return "no cumple con ninguno" if ok == 0 else f"depende del método (cumple con {ok} de {n})"


# --- escenarios ------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Escenarios:
    divisas: tuple[str, ...]
    nivel0: dict[str, float]
    costo_hoy: float
    cuotas: dict[str, np.ndarray]           # variante -> costo en cuotas por escenario
    ultima: dict[str, np.ndarray]           # variante -> valor de la canasta el día del pago / valor hoy
    pasos: tuple[int, ...]
    desde: str
    hasta: str
    n_ventanas: int
    n_independientes: int


def escenarios(vistas, montos: dict[str, float], meses: int, sims: int = TRAYECTORIAS,
               semilla: int = SEMILLA) -> Escenarios:
    divisas = tuple(montos)
    m = np.array([float(montos[d]) for d in divisas])
    if meses < 1 or not (m > 0).all():
        raise ValueError("meses >= 1 y montos > 0")
    desde = muestra_comun(vistas, divisas)
    f = niveles_factores(vistas, divisas, desde)            # fechas comunes, sin relleno
    niv = pd.DataFrame({d: f["TRM"] * (1.0 if d == "USD" else f[f"USD por {d}"]) for d in divisas})
    nivel0 = niv.iloc[-1].to_numpy(float)
    peso = m * nivel0 / float(m @ nivel0)
    plan = PlanCompra(tuple(range(1, meses + 1)), (1.0,) * meses)

    limite = desplazar_meses(niv.index[-1], -meses)
    inicios = niv.index[niv.index <= limite]
    base = niv.loc[inicios].to_numpy(float)
    # la misma ventana para todas las divisas: conserva cómo se movieron juntas
    razones = np.stack([niv.to_numpy(float)[_asof_pos(niv, inicios + pd.DateOffset(months=k))] / base
                        for k in plan.meses], axis=1)
    cuotas = {"ventanas": costo_cuotas(m, nivel0, razones)}
    ultima = {"ventanas": razones[:, -1, :] @ peso}
    pasos = pasos_por_compra(niv.iloc[:, 0], plan, desde)
    for v, motor in MOTORES.items():
        s = simular_conjunto(vistas, divisas, motor, sims, semilla, largo=max(pasos))
        r = np.exp(np.stack([s.acum[k - 1] for k in pasos], axis=1))
        cuotas[v], ultima[v] = costo_cuotas(m, nivel0, r), r[:, -1, :] @ peso
    span = (inicios[-1].year - inicios[0].year) * 12 + inicios[-1].month - inicios[0].month + meses
    return Escenarios(divisas, dict(zip(divisas, nivel0.tolist())), float(m @ nivel0), cuotas, ultima, pasos,
                      str(niv.index[0].date()), str(niv.index[-1].date()), len(inicios), span // meses)


# --- supuestos ---------------------------------------------------------------------------------------
def ids_del_caso() -> list[str]:
    return [i for i, *_ in FIJOS]


def sembrar(reg: Registro, autor: str) -> list[tuple[str, bool]]:
    """Registra los supuestos que falten; nunca pisa una edición. Devuelve [(id, se_agregó)]."""
    hay, hecho = set(reg.ids()), []
    for id, valor, unidad, por_que in FIJOS:
        if id not in hay:
            reg.agregar(id, valor, unidad, ORIGEN_ILUSTRATIVO, por_que, autor)
        hecho.append((id, id not in hay))
    return hecho


# --- cálculo -------------------------------------------------------------------------------------------
def calcular(datos: DatosDivisas, c: ConjuntoSupuestos, sims: int, semilla: int,
             respaldo: tuple[dict, str]) -> tuple[dict, dict[str, Cifra]]:
    """(resultado numérico para el hash, cifras con linaje)."""
    S = lambda id: Cifra.de_supuesto(c.supuesto(id))          # noqa: E731
    D = Cifra.derivada
    montos = {i.split(".")[2].upper(): S(i) for i in c.pins if i.startswith("pagos.monto.")}
    meses, margen, tol = S("pagos.meses"), S("pagos.presupuesto_margen_pct"), S("pagos.tolerancia_pct")
    e = escenarios(datos.vistas, {d: v.valor for d, v in montos.items()}, int(meses.valor), sims, semilla)
    K: dict[str, Cifra] = {"meses": meses, "margen": margen, "tolerancia": tol}
    for d, monto in montos.items():
        K[f"monto.{d}"] = monto
        K[f"nivel.{d}"] = Cifra.de_dato(e.nivel0[d], f"COP/{d}", "processed/divisas.csv",
                                        f"divisa={d};fecha={e.hasta};columna=cop_por_unidad", datos.hash)
        K[f"prima.{d}"] = S(f"pagos.prima_forward.{d.lower()}")
        K[f"parte.{d}"] = D(monto.valor * e.nivel0[d], "COP", "monto × nivel de hoy", [monto, K[f"nivel.{d}"]])
    partes = [K[f"parte.{d}"] for d in montos]
    K["costo_hoy"] = D(e.costo_hoy, "COP", "Σ monto × nivel de hoy", partes)
    K["presupuesto"] = D(e.costo_hoy * (1 + margen.valor / 100), "COP", "costo hoy × (1 + margen/100)",
                         [K["costo_hoy"], margen])
    m, n0 = (np.array([montos[d].valor for d in montos], float), np.array([e.nivel0[d] for d in montos]))
    K["forward.costo"] = D(costo_forward(m, n0, np.array([K[f"prima.{d}"].valor for d in montos], float),
                                         int(meses.valor)), "COP",
                           "Σ monto × nivel de hoy × (1 + prima/100)^(meses/12)",
                           partes + [K[f"prima.{d}"] for d in montos] + [meses])
    K["forward.prob_superar"] = D(100.0 * (K["forward.costo"].valor > K["presupuesto"].valor), "%",
                                  "costo cierto: 100 si supera el presupuesto, 0 si no",
                                  [K["forward.costo"], K["presupuesto"]])
    K["hoy.prob_superar"] = D(100.0 * (e.costo_hoy > K["presupuesto"].valor), "%",
                              "costo cierto: 100 si supera el presupuesto, 0 si no", [K["costo_hoy"], K["presupuesto"]])
    serie = Cifra.de_dato(e.n_ventanas, "ventanas", "processed/divisas.csv",
                          f"fechas comunes de {', '.join(montos)} desde {e.desde}", datos.hash)
    K["ventanas.n"] = serie
    K["ventanas.independientes"] = D(e.n_independientes, "ventanas", "meses cubiertos / meses del plan (sin traslape)",
                                     [serie, meses])
    K["pasos_ultima"] = D(e.pasos[-1], "días con dato", "mediana de observaciones entre el inicio y la última compra",
                          [serie, meses])
    ins = partes + [meses, serie]
    for v in VARIANTES:
        cola = (f", {NOMBRE[v].lower()}" + ("" if v == "ventanas" else
                f" ({MOTORES[v]}), {sims} trayectorias, semilla {semilla}, muestra desde {e.desde}"))
        for x in MEZCLAS:
            costo = mezclar(e.costo_hoy, e.cuotas[v], x / 100)
            p, que = f"{v}.hoy{x}", f"del costo con {x} % hoy y el resto en cuotas"
            K[f"{p}.p50"] = D(float(np.median(costo)), "COP", f"mediana {que}{cola}", ins)
            K[f"{p}.p95"] = D(float(np.percentile(costo, 95)), "COP", f"percentil 95 {que}{cola}", ins)
            K[f"{p}.prob_superar"] = D(100 * float(np.mean(costo > K["presupuesto"].valor)), "%",
                                       f"100 × fracción con costo > presupuesto, {que}{cola}", ins + [K["presupuesto"]])
        log = np.log(e.ultima[v])
        K[f"{v}.deriva"] = D(100 * float(np.expm1(np.median(log))), "%",
                             f"cambio mediano del valor de la canasta hasta el día del pago{cola}", ins)
        K[f"{v}.ancho"] = D(100 * float(log.std(ddof=1)), "%",
                            f"100 × desvío del cambio logarítmico de la canasta hasta el día del pago{cola}", ins)
    datos_r, hash_r = respaldo
    for h, f in datos_r["canasta"]["cobertura"]["filtrada"].items():
        for k in ("cobertura", "ic_inf", "ic_sup", "n_efectivo"):
            K[f"resp.{h}.{k}"] = Cifra.de_dato(f[k], "adimensional" if k != "n_efectivo" else "ventanas", ARCHIVO_RESPALDO,
                                               f"canasta;variante=filtrada;h={h};campo={k}", hash_r)
    return {k: v.valor for k, v in K.items()}, K


# --- reporte ----------------------------------------------------------------------------------------------
def _nombre(x: int) -> str:
    return "Todo en cuotas mensuales" if x == 0 else f"Mixto: {x} % hoy, resto en cuotas"


def _reporte_md(K: dict[str, Cifra], ficha: Ficha) -> str:
    R = Reporte()
    divisas = [k.split(".")[1] for k in K if k.startswith("monto.")]
    cop, pct = (lambda k: R.r(K[k], 0)), (lambda k: R.r(K[k], 1))
    nu = lambda k, d=0: R.r(K[k], d, unidad=False)                       # noqa: E731
    tol = float(K["tolerancia"].valor)
    ciertas = [("Comprar todo hoy", "costo_hoy", "hoy.prob_superar"),
               ("Contrato a plazo (prima ILUSTRATIVA)", "forward.costo", "forward.prob_superar")]
    filas = [(K[p].valor, nombre, f"| {nombre} | {cop(c)} | costo cierto | {pct(p)} | {pct(p)} | {pct(p)} | "
              f"{veredicto([K[p].valor], tol)} |") for nombre, c, p in ciertas]
    for x in MEZCLAS:
        ps = [K[f"{v}.hoy{x}.prob_superar"].valor for v in VARIANTES]
        filas.append((K[f"motor.hoy{x}.prob_superar"].valor, _nombre(x),
                      f"| {_nombre(x)} | {cop(f'motor.hoy{x}.p50')} | {cop(f'motor.hoy{x}.p95')} | "
                      + " | ".join(pct(f"{v}.hoy{x}.prob_superar") for v in VARIANTES)
                      + f" | {veredicto(ps, tol)} |"))
    tabla = "\n".join(f for _, _, f in sorted(filas, key=lambda t: (t[0], t[1])))
    por_metodo = "\n".join(
        f"| {_nombre(x)} | " + " | ".join(f"{cop(f'{v}.hoy{x}.p50')} | {cop(f'{v}.hoy{x}.p95')}" for v in VARIANTES) + " |"
        for x in MEZCLAS)
    pagos = "\n".join(f"| {d} | {nu(f'monto.{d}')} | {R.r(K[f'nivel.{d}'])} | {cop(f'parte.{d}')} | {pct(f'prima.{d}')} |"
                      for d in divisas)
    causa = "\n".join(f"| {NOMBRE[v]} | {pct(f'{v}.deriva')} | {pct(f'{v}.ancho')} |" for v in VARIANTES)
    hs = sorted({int(k.split(".")[1]) for k in K if k.startswith("resp.")})
    resp = "; ".join(f"a {h} días, {nu(f'resp.{h}.cobertura', 3)} (intervalo de {nu(f'resp.{h}.ic_inf', 2)} a "
                     f"{nu(f'resp.{h}.ic_sup', 2)}, {nu(f'resp.{h}.n_efectivo')} ventanas independientes)" for h in hs)
    return f"""# Caso: pagos en varias divisas

> **{AVISO}** Este reporte compara estrategias; no dice cuál elegir.

Generado por `python -m laboratorio.motor {CASO}`. Cada cifra lleva un `#hash` que remite al apéndice.
Montos, plazo, presupuesto, tolerancia y primas son valores **ILUSTRATIVOS**.

## Los pagos

Hay que pagar esto dentro de {nu('meses')} meses. Los niveles son del {ficha.parametros['hasta']}, la última fecha de los
datos versionados.

| Divisa | Monto | Pesos por unidad | Valor hoy | Prima anual del contrato a plazo (ILUSTRATIVA) |
|---|---:|---:|---:|---:|
{pagos}

Comprar todo hoy cuesta {cop('costo_hoy')}. El presupuesto es {cop('presupuesto')}: ese costo más {pct('margen')}.

## Tu tolerancia

Con una probabilidad máxima aceptable de superar el presupuesto de {pct('tolerancia')}:

| Estrategia | Costo mediano (motor) | Percentil 95 (motor) | P(superar): ventanas | P(superar): motor | P(superar): sensibilidad | ¿Cumple la tolerancia? |
|---|---:|---:|---:|---:|---:|---|
{tabla}

Están en orden de P(superar) según el motor. El orden no es una preferencia: no mide lo que cuesta tener el dinero
hoy, ni el cupo de crédito que pide un contrato a plazo. La mediana resume escenarios; no es un pronóstico.

**Respaldo: {SIN_RESPALDO}.** Lo más cercano que se midió es otra canasta (un tercio en dólares, un tercio en euros y
un tercio en pesos mexicanos), con el mismo motor y su intervalo del 95 %: {resp}. Este caso
usa otros montos, otra divisa (yuan), un plazo más largo y un costo promedio en vez de un valor final.

## Por qué difieren los tres métodos

| Método | Cambio mediano de la canasta hasta el pago | Desvío de ese cambio |
|---|---:|---:|
{causa}

- **Ventanas históricas:** repite lo que pasó en {nu('ventanas.n')} ventanas desde {ficha.parametros['desde']}. Se traslapan:
  equivalen a unas {nu('ventanas.independientes')} independientes.
- **Motor conjunto:** remuestrea choques divididos por la volatilidad de su época y los lleva a la de hoy. Si hoy
  el mercado está más agitado que su promedio, los escenarios se abren.
- **Sin filtrar:** remuestrea los cambios diarios tal como ocurrieron, sin mirar la volatilidad de hoy.

Los tres usan solo años de flotación y conservan cómo se movieron juntas las divisas. El motor supone que esa
relación no cambia, y en una crisis puede cambiar.

| Estrategia | Ventanas: mediana | Ventanas: p95 | Motor: mediana | Motor: p95 | Sensibilidad: mediana | Sensibilidad: p95 |
|---|---:|---:|---:|---:|---:|---:|
{por_metodo}

![Costo de cada estrategia](figs/{FIGURA})

## El contrato a plazo

Su costo ({cop('forward.costo')}) sale de primas **supuestas**, no de una cotización: la paridad de tasas pide la tasa
de cada país, que no está en los datos. Para usar este renglón hay que cambiar la prima por la de un banco.

Comparado con comprar hoy parece más caro, pero no es la misma cuenta: comprar hoy pide todo el dinero ahora, y el
contrato, dentro de {nu('meses')} meses. Los dos cuestan lo mismo si el dinero guardado rinde exactamente la prima.

## Limitaciones

- No incluye el rendimiento del dinero mientras espera, comisiones, diferencial de compra y venta ni impuestos.
- La última cuota se compra el día del pago ({nu('pasos_ultima')} días con dato): no hay margen para retrasos.
- Ningún método contiene un choque más grande que los ya vistos desde {ficha.parametros['desde']}.
- La compra en cuotas empieza dentro de un mes. En el caso de la compra de dólares la primera es hoy.

## Ficha de la corrida

- Corrida `{ficha.run_id}`; caso `{ficha.caso}`; {formatear(ficha.parametros['trayectorias'], 0)} trayectorias; semilla {ficha.semilla}.
- Hash de datos `{ficha.hash_datos}`
- Hash de supuestos `{ficha.hash_supuestos}`
- Hash de código `{ficha.hash_codigo}`
- Hash de resultado `{ficha.hash_resultado}`

## Apéndice: fuente y hash de cada cifra

{R.apendice()}
"""


def figura(r: dict, ruta: Path) -> Path:
    """Mediana y percentil 95 de cada estrategia con los tres métodos, y el presupuesto."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(8, 4.2))
    marcas, colores = {"ventanas": "o", "motor": "s", "sensibilidad": "^"}, ("#0072B2", "#D55E00", "#595959")
    for j, (v, col) in enumerate(zip(VARIANTES, colores)):
        y = np.arange(len(MEZCLAS)) + (j - 1) * 0.2
        a = np.array([r[f"{v}.hoy{x}.p50"] for x in MEZCLAS]) / 1e6
        b = np.array([r[f"{v}.hoy{x}.p95"] for x in MEZCLAS]) / 1e6
        ax.hlines(y, a, b, color=col, lw=2)
        ax.plot(a, y, marcas[v], color=col, ms=6, label=NOMBRE[v])
        ax.plot(b, y, "|", color=col, ms=12, mew=2)
    ax.axvline(r["presupuesto"] / 1e6, color="black", ls="--", lw=1.2)
    ax.annotate("Presupuesto", (r["presupuesto"] / 1e6, -0.52), xytext=(4, 0), textcoords="offset points", fontsize=9)
    ax.set_yticks(range(len(MEZCLAS)), ["Todo en cuotas", *[f"{x} % hoy" for x in MEZCLAS[1:]]])
    ax.set_ylim(len(MEZCLAS) - 0.4, -0.7)
    ax.set_xlabel("Millones de pesos: de la mediana (marca) al percentil 95 (raya vertical)")
    ax.legend(loc="lower right", fontsize=8, frameon=False)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    ruta.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(ruta, dpi=120)
    plt.close(fig)
    return ruta


# --- orquestación -------------------------------------------------------------------------------------------
def _entradas(raiz: Path):
    datos = DatosDivisas(raiz / "data/processed", raiz / "data/raw")
    archivos = datos.archivos() | {ARCHIVO_RESPALDO: raiz / RUTA_RESPALDO}
    return datos, archivos, Registro(raiz / "data/supuestos/registro.jsonl")


def ejecutar(raiz: str | Path = ".", autor: str = "analista", trayectorias: int = TRAYECTORIAS,
             semilla: int = SEMILLA) -> tuple[Ficha, Path, Path]:
    raiz = Path(raiz)
    exigir_arbol_limpio(raiz)
    datos, archivos, reg = _entradas(raiz)
    sembrar(reg, autor)
    exigir_arbol_limpio(raiz, " (el registro de supuestos cambió en esta ejecución)")
    c = reg.conjunto_vigente(ids_del_caso())
    r, K = calcular(datos, c, int(trayectorias), int(semilla), cargar_respaldo(raiz))
    divisas = [k.split(".")[1] for k in r if k.startswith("monto.")]
    desde = muestra_comun(datos.vistas, divisas)
    hasta = niveles_factores(datos.vistas, divisas, desde).index[-1]
    ficha = construir_ficha(CASO, archivos, c, int(semilla),
                            {"trayectorias": int(trayectorias), "motor": MOTOR_CASO, "sensibilidad": MOTOR_SENSIBILIDAD,
                             "desde": str(desde.date()), "hasta": str(hasta.date())},
                            r, raiz / "src/laboratorio")
    ruta = registrar(ficha, r, raiz)
    figura(r, raiz / "reports/figs" / FIGURA)
    reporte = raiz / "reports" / f"{CASO}.md"
    reporte.write_text(_reporte_md(K, ficha), encoding="utf-8", newline="\n")
    return ficha, ruta, reporte


def reproducir_corrida(ruta_ficha: str | Path, raiz: str | Path = ".") -> tuple[bool, str]:
    from ..ficha import cargar
    raiz, ficha = Path(raiz), cargar(ruta_ficha)
    datos, archivos, reg = _entradas(raiz)
    c = reg.conjunto(ficha.pins_supuestos)
    return reproducir_ficha(ficha, lambda f: calcular(datos, c, f.parametros["trayectorias"], f.semilla,
                                                      cargar_respaldo(raiz))[0],
                            archivos, c, raiz / "src/laboratorio")
