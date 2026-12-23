"""Semáforo de evidencia (M4): qué se puede afirmar de cada divisa a cada horizonte.

El estado de cada casilla se CALCULA a partir de los dos respaldos versionados
(`data/respaldo/prueba_final.json` para USD y `prueba_multidivisa.json` para las demás):

- respaldado:   su hipótesis confirmatoria pasó con Holm. Única casilla con pronóstico central.
- descriptivo:  se midió la cobertura del motor, pero no hay confirmatoria aprobada (no existía,
                o se probó y no pasó), o quedan menos de 30 ventanas independientes.
- sin_respaldo: no se midió nada fuera de muestra.

`proyectar` es la única puerta de salida de un pronóstico: fuera de «respaldado» devuelve el rango
y NO devuelve la mediana, para que ninguna vista pueda mostrarla por descuido.
"""
from __future__ import annotations

import json
import math
from dataclasses import dataclass
from pathlib import Path

from . import respaldo, respaldo_divisas
from .cifras import Cifra, Reporte, formatear
from .ficha import hash_archivo, hash_contenido

RESPALDADO, DESCRIPTIVO, SIN_RESPALDO = "respaldado", "descriptivo", "sin_respaldo"
# símbolo distinto además del color: el color nunca es el único código
ETIQUETAS = {RESPALDADO: ("●", "azul", "Respaldado"),
             DESCRIPTIVO: ("◐", "ámbar", "Descriptivo"),
             SIN_RESPALDO: ("○", "gris", "Sin respaldo fuera de muestra")}
N_EFECTIVO_MINIMO = 30
HORIZONTES = (1, 5, 21, 63, 126, 252)
AVISO = "No es asesoría financiera; los rangos describen incertidumbre estadística, no promesas."
SALIDA = Path("reports") / "evidencia.md"
CARPETA_SELLOS = Path("pronosticos")


@dataclass(frozen=True)
class Casilla:
    divisa: str
    h: int
    estado: str
    motivo: str
    modelo: str | None = None              # el que pasó la confirmatoria
    cifras: dict[str, Cifra] | None = None

    @property
    def etiqueta(self) -> str:
        simbolo, _, texto = ETIQUETAS[self.estado]
        return f"{simbolo} {texto}"


def clasificar(confirmatoria: dict | None, cobertura: dict | None) -> tuple[str, str]:
    """(estado, motivo) de una casilla con lo que se midió de ella."""
    if confirmatoria is not None and confirmatoria["exito"]:
        return RESPALDADO, "hipótesis confirmatoria aprobada con Holm"
    if cobertura is None:
        return SIN_RESPALDO, ("la confirmatoria no pasó y no se midió la cobertura" if confirmatoria
                              else "no se evaluó fuera de muestra")
    motivo = "confirmatoria no aprobada" if confirmatoria else "sin prueba confirmatoria"
    if cobertura["n_efectivo"] < N_EFECTIVO_MINIMO:
        motivo += f"; solo {cobertura['n_efectivo']} ventanas independientes"
    if not cobertura["compatible"]:
        motivo += "; la cobertura medida no es compatible con el 95 %"
    return DESCRIPTIVO, motivo


def _fuentes(raiz: Path) -> dict[str, tuple[dict, dict, str, str]]:
    """divisa → (confirmatorias por h, coberturas por h, archivo, prefijo de ubicación)."""
    from ..backtest.final import MOTOR_CASO
    usd = json.loads((raiz / respaldo.RUTA).read_text(encoding="utf-8"))
    otras = json.loads((raiz / respaldo_divisas.RUTA).read_text(encoding="utf-8"))
    out = {"USD": (usd["confirmatorias"], usd["cobertura"].get(MOTOR_CASO, {}), respaldo.ARCHIVO,
                   f"motor={MOTOR_CASO}")}
    for d in otras["cobertura"]:
        out[d] = (otras["confirmatorias"].get(d, {}), otras["cobertura"][d], respaldo_divisas.ARCHIVO,
                  f"divisa={d};motor={otras['motor']}")
    return out


def tabla(raiz: str | Path = ".", horizontes=HORIZONTES) -> dict[tuple[str, int], Casilla]:
    raiz = Path(raiz)
    hashes = {respaldo.ARCHIVO: hash_archivo(raiz / respaldo.RUTA),
              respaldo_divisas.ARCHIVO: hash_archivo(raiz / respaldo_divisas.RUTA)}
    out = {}
    for d, (conf, cob, archivo, donde) in _fuentes(raiz).items():
        for h in horizontes:
            c, b = conf.get(str(h)), cob.get(str(h))
            estado, motivo = clasificar(c, b)

            def cifra(valor, unidad, seccion, campo, archivo=archivo, donde=donde, h=h):
                return Cifra.de_dato(valor, unidad, archivo, f"{seccion};{donde};h={h};campo={campo}", hashes[archivo])

            cifras = {}
            if c is not None:
                cifras |= {k: cifra(c[k], "adimensional", "confirmatorias", k) for k in ("relativo", "p_holm")}
            if b is not None:
                cifras |= {k: cifra(b[k], "adimensional", "cobertura", k) for k in ("cobertura", "ic_inf", "ic_sup")}
                cifras["n_efectivo"] = cifra(int(b["n_efectivo"]), "ventanas", "cobertura", "n_efectivo")
            out[(d, h)] = Casilla(d, h, estado, motivo, c["campeon"] if estado == RESPALDADO else None, cifras)
    return out


def proyectar(casilla: Casilla, modelo: str, niveles, q, nivel_cop: float) -> dict[str, float]:
    """Percentiles en pesos de un pronóstico (rendimientos logarítmicos `q` desde `nivel_cop`).

    La mediana sale solo si la casilla está respaldada y `modelo` es el que pasó la prueba."""
    por_nivel = {round(float(n), 6): nivel_cop * math.exp(x) for n, x in zip(niveles, q, strict=True)}
    out = {"p5": por_nivel[0.05], "p95": por_nivel[0.95]}
    if casilla.estado == RESPALDADO and modelo == casilla.modelo:
        out["mediana"] = por_nivel[0.5]
    return out


def ultimo_sello(raiz: str | Path = ".") -> Path:
    sellos = sorted((Path(raiz) / CARPETA_SELLOS).glob("*.json"))
    if not sellos:
        raise FileNotFoundError("no hay pronósticos sellados")
    return sellos[-1]


def generar(raiz: str | Path = ".", sello: str | Path | None = None) -> Path:
    """Escribe reports/evidencia.md. `sello`: archivo de pronosticos/ (por defecto, el último)."""
    raiz = Path(raiz)
    ruta_sello = Path(sello) if sello else ultimo_sello(raiz)
    s = json.loads(ruta_sello.read_text(encoding="utf-8"))
    casillas = tabla(raiz)
    divisas = list(dict.fromkeys(d for d, _ in casillas))
    R = Reporte()
    L = ["# Semáforo de evidencia (Vektor FX, M4)", "", AVISO, "",
         "Generado por `python -m laboratorio.motor evidencia`. El estado de cada casilla se calcula de los "
         "respaldos de las dos pruebas prerregistradas; ninguno se escribe a mano.", "",
         "| Estado | Qué significa | Qué se muestra |", "|---|---|---|",
         f"| {ETIQUETAS[RESPALDADO][0]} Respaldado | Su hipótesis confirmatoria pasó con Holm | Mediana y rango del 5 % al 95 % |",
         f"| {ETIQUETAS[DESCRIPTIVO][0]} Descriptivo | Se midió la cobertura, sin confirmatoria aprobada o con menos de "
         f"{N_EFECTIVO_MINIMO} ventanas independientes | Solo el rango |",
         f"| {ETIQUETAS[SIN_RESPALDO][0]} Sin respaldo fuera de muestra | No se evaluó | Solo el rango, con esta etiqueta |", "",
         "## Divisa por horizonte (días hábiles)", "",
         "| Divisa | " + " | ".join(str(h) for h in HORIZONTES) + " |", "|---|" + "---|" * len(HORIZONTES)]
    L += [f"| {d}/COP | " + " | ".join(casillas[(d, h)].etiqueta for h in HORIZONTES) + " |" for d in divisas]
    resp = [c for c in casillas.values() if c.estado == RESPALDADO]
    mejoras = [100 * (1 - c.cifras["relativo"].valor) for c in resp]
    L += ["", f"Hay {len(resp)} casillas respaldadas de {len(casillas)}, en estos horizontes: "
          + ", ".join(str(h) for h in sorted({c.h for c in resp})) + " (días hábiles). «Respaldado» solo dice que el "
          f"error promedio del modelo fue menor que el de una línea base simple (entre {formatear(min(mejoras), 1)} % y "
          f"{formatear(max(mejoras), 1)} % menor). No dice nada de las colas ni de que el pronóstico sirva para ganar dinero.",
          "",
          "## Detalle", "",
          "| Divisa | Días | Estado | Por qué | CRPS/base | p (Holm) | Cobertura del rango del 95 % | Ventanas independientes |",
          "|---|---|---|---|---|---|---|---|"]
    for (d, h), c in casillas.items():
        x = c.cifras
        L.append(f"| {d} | {h} | {c.etiqueta} | {c.motivo} | "
                 + (R.r(x["relativo"], 3) if "relativo" in x else "—") + " | "
                 + (R.r(x["p_holm"], 3) if "p_holm" in x else "—") + " | "
                 + (f"{R.r(x['cobertura'], 3)} ({R.r(x['ic_inf'], 2)} a {R.r(x['ic_sup'], 2)})" if "cobertura" in x else "—")
                 + " | " + (R.r(x["n_efectivo"], 0, unidad=False) if "n_efectivo" in x else "—") + " |")
    L += ["", "La cobertura es la del motor de escenarios (`bootstrap_est_filtrado`), no la del modelo de la confirmatoria.", "",
          f"## Pronósticos del sello del {s['fecha_sello']}", "",
          "Pesos por unidad de la divisa. La mediana aparece solo en las casillas respaldadas. Son los cuantiles ya "
          f"sellados en `{CARPETA_SELLOS.as_posix()}/{ruta_sello.name}`; aquí no se vuelve a pronosticar.", "",
          "| Divisa | Último valor | Días | Estado | Mediana | Rango del 5 % al 95 % | Modelo |", "|---|---|---|---|---|---|---|"]
    archivo, huella = f"{CARPETA_SELLOS.as_posix()}/{ruta_sello.name}", hash_contenido(ruta_sello)
    for d in divisas:
        v = s["divisas"].get(d)
        if v is None:
            continue
        nivel = Cifra.de_dato(v["nivel_cop"], "", archivo, f"divisa={d};nivel_cop", huella)
        for h, p in v["horizontes"].items():
            c = casillas[(d, int(h))]
            valores = proyectar(c, p["modelo"], s["niveles"], p["q"], v["nivel_cop"])

            def cifra(k, etiqueta, d=d, h=h, valores=valores, nivel=nivel):
                q = Cifra.de_dato(valores[k], "", archivo, f"divisa={d};h={h};{etiqueta}", huella)
                return R.r(Cifra.derivada(valores[k], "", "nivel_cop × exp(cuantil)", [nivel, q]), 2)

            L.append(f"| {d} | {R.r(nivel, 2)} ({v['origen']}) | {h} | {c.etiqueta} | "
                     + (cifra("mediana", "q=0,5") if "mediana" in valores else "no se muestra")
                     + f" | {cifra('p5', 'q=0,05')} a {cifra('p95', 'q=0,95')} | `{p['modelo']}` |")
    L += ["", "## Apéndice: fuentes y hashes", "", R.apendice(), ""]
    destino = raiz / SALIDA
    destino.write_text("\n".join(L), encoding="utf-8", newline="\n")
    return destino
