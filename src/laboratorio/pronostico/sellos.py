"""Pronósticos sellados (M3, Vektor FX): sección 7 de docs/prerregistro_multidivisa.md.

  PYTHONPATH=src python -m laboratorio.pronostico sellar [--motivo-fuera-de-dia TEXTO] [--sin-commit]
  PYTHONPATH=src python -m laboratorio.pronostico evaluar

`sellar` escribe pronosticos/AAAA-MM-DD.json con los 11 cuantiles del rendimiento logarítmico
acumulado de las siete divisas frente al peso (USD, EUR, MXN, JPY, CNY, CHF, BRL):
  - a 1 día, `lightgbm_cuantiles`; a 5, 21, 63 y 252 días, `bootstrap_est_filtrado` (el motor);
  - y, el mismo día, `sim_hist_pond` en los mismos horizontes (la referencia de `evaluar`);
con el origen (último dato de cada divisa), el nivel en pesos, los hashes de código, entorno y
datos, y luego hace commit de ese único archivo. Los sellos no se editan nunca (hay prueba).

Reglas fijadas en el prerregistro, aquí en código: un sello por semana ISO; el día es el primer
día hábil de la semana (si no, el sello exige un motivo, que queda escrito en él); no hay sellos
con fecha atrasada (la fecha del sello es la del día en que corre); `evaluar` puntúa solo
horizontes vencidos y no hace pruebas formales antes de 40 sellos vencidos.

No es asesoría financiera; los rangos describen incertidumbre estadística, no promesas.
"""
from __future__ import annotations

import json
import subprocess
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from pathlib import Path

import numpy as np
import pandas as pd

from ..backtest import final as F
from ..backtest.catalogo import FABRICAS, FABRICAS_LARGOS
from ..backtest.datos import Vista, construir_vista
from ..backtest.datos_divisas import DIVISAS_NUEVAS, vista_divisa
from ..backtest.ejecucion import sha256_archivo
from ..backtest.particion import NIVELES

DIVISAS = ("USD",) + DIVISAS_NUEVAS
CARPETA = Path("pronosticos")
REPORTE = Path("reports") / "pronosticos.md"
# Datos al día: otra carpeta, nunca data/raw ni data/processed (congelados para la prueba final y
# la evaluación retrospectiva). data/al_dia/raw se arma con las fuentes de data/raw/MANIFEST.csv;
# `python -m laboratorio.datos.limpieza --raw data/al_dia/raw --salida data/al_dia/processed`.
DATOS_AL_DIA = Path("data") / "al_dia"
ARCHIVOS_DATOS = ("divisas.csv", "trm.csv", "externas_diario.csv", "tasas_diarias.csv")
PAQUETES = F.PAQUETES + ("scikit-learn",)
# Sección 7: qué modelo sella cada horizonte, y la referencia sellada el mismo día.
SELLADOS = {1: "lightgbm_cuantiles", 5: "bootstrap_est_filtrado", 21: "bootstrap_est_filtrado",
            63: "bootstrap_est_filtrado", 252: "bootstrap_est_filtrado"}
REFERENCIA = "sim_hist_pond"
HORIZONTES_SELLO = tuple(SELLADOS)
MIN_SELLOS_PRUEBA = 40
H_PRIMERA_PRUEBA = 63
AVISO = "No es asesoría financiera; los rangos describen incertidumbre estadística, no promesas."
# Festivos de Colombia (ley 51 de 1983 y fechas fijas) que caen en lunes 2026-2028: solo sirven
# para saber si el día es el primer día hábil de la semana; se pueden ampliar sin tocar sellos.
FESTIVOS = {date.fromisoformat(d) for d in (
    "2026-01-12", "2026-03-23", "2026-05-18", "2026-06-08", "2026-06-15", "2026-06-29",
    "2026-08-17", "2026-10-12", "2026-11-02", "2026-11-16", "2026-12-08", "2026-12-25",
    "2027-01-01", "2027-01-11", "2027-03-22", "2027-03-25", "2027-03-26", "2027-05-10",
    "2027-05-31", "2027-06-07", "2027-07-05", "2027-07-20", "2027-08-16", "2027-10-18",
    "2027-11-01", "2027-11-15", "2027-12-08", "2028-01-10", "2028-03-20", "2028-04-13",
    "2028-04-14", "2028-05-01", "2028-05-29", "2028-06-19", "2028-06-26", "2028-07-03",
    "2028-07-20", "2028-08-07", "2028-08-21", "2028-10-16", "2028-11-06", "2028-11-13",
    "2028-12-08", "2028-12-25")}


def es_primer_dia_habil(d: date, festivos=FESTIVOS) -> bool:
    lunes = d - timedelta(days=d.weekday())
    for k in range(5):
        x = lunes + timedelta(days=k)
        if x not in festivos:
            return x == d
    return False


def cargar_vistas(raiz: Path, proc: Path | None = None) -> dict[str, Vista]:
    """Toda la historia de las siete divisas desde `proc` (por defecto data/al_dia/processed).
    Solo para sellar y evaluar (la evaluación retrospectiva ya se corrió)."""
    proc = Path(raiz) / DATOS_AL_DIA / "processed" if proc is None else Path(proc)
    trm = pd.read_csv(proc / "trm.csv", parse_dates=["fecha"], index_col="fecha")
    ext = pd.read_csv(proc / "externas_diario.csv", parse_dates=["fecha"], index_col="fecha")
    tas = pd.read_csv(proc / "tasas_diarias.csv", parse_dates=["fecha"], index_col="fecha")
    externas = pd.concat([ext[["brent_usd", "dolar_amplio", "fed_funds"]], tas[["politica"]]],
                         axis=1, sort=True)
    vistas = {"USD": construir_vista(trm, externas)}
    for d in DIVISAS_NUEVAS:
        vistas[d] = vista_divisa(raiz, d, corte=None, proc=proc)
    return vistas


def _cuantiles(fabrica, vista: Vista, h: int) -> np.ndarray:
    modelo = fabrica()
    modelo.ajustar(vista)
    q = modelo.pronosticar(vista, np.array([vista.n - 1]), NIVELES)[h][0]
    if not np.all(np.diff(q) >= 0):
        raise RuntimeError("cuantiles no monótonos")
    return q


def _fabrica(modelo: str, h: int):
    return (FABRICAS_LARGOS if h > 63 else FABRICAS)[modelo][0]


def pronosticos_divisa(vista: Vista) -> dict:
    out = {"origen": str(vista.fechas[-1].date()), "nivel_cop": float(np.exp(vista.logp[-1])),
           "horizontes": {}}
    for h, modelo in SELLADOS.items():
        q = _cuantiles(_fabrica(modelo, h), vista, h)
        qb = _cuantiles(_fabrica(REFERENCIA, h), vista, h)
        out["horizontes"][str(h)] = {"modelo": modelo, "q": [float(x) for x in q],
                                     "referencia": REFERENCIA, "q_referencia": [float(x) for x in qb]}
    return out


def _git(raiz: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(raiz), *args], capture_output=True, text=True)


def sellar(raiz=".", hoy: date | None = None, motivo_fuera_de_dia: str | None = None,
           commit: bool = True, vistas: dict[str, Vista] | None = None,
           notas_datos: str | None = None) -> Path:
    raiz = Path(raiz)
    hoy = hoy or date.today()
    carpeta = raiz / CARPETA
    archivo = carpeta / f"{hoy.isoformat()}.json"
    if archivo.exists():
        raise RuntimeError(f"ya existe el sello {archivo.name}: los sellos no se rehacen")
    semana = hoy.isocalendar()[:2]
    for p in carpeta.glob("*.json") if carpeta.exists() else []:
        if date.fromisoformat(p.stem).isocalendar()[:2] == semana:
            raise RuntimeError(f"ya hay un sello en la semana {semana[1]} de {semana[0]}: {p.name}")
    primer_dia = es_primer_dia_habil(hoy)
    if not primer_dia and not motivo_fuera_de_dia:
        raise RuntimeError(f"{hoy} no es el primer día hábil de su semana: el prerregistro fija ese "
                           "día. Si hay un motivo (p. ej. el primer sello), pásalo con "
                           "--motivo-fuera-de-dia y quedará escrito en el sello.")
    vistas = cargar_vistas(raiz) if vistas is None else vistas
    proc = raiz / DATOS_AL_DIA / "processed"
    crudos = raiz / DATOS_AL_DIA / "raw"
    sello = {
        "fecha_sello": hoy.isoformat(),
        "creado": datetime.now().astimezone().isoformat(timespec="seconds"),
        "primer_dia_habil": primer_dia,
        "motivo_fuera_de_dia": None if primer_dia else motivo_fuera_de_dia,
        "aviso": AVISO,
        "serie": "rendimiento logarítmico acumulado de X/COP (pesos por unidad) desde el origen",
        "niveles": [float(x) for x in NIVELES],
        "hash_codigo": F.hash_codigo(),
        "hash_entorno": F.hash_entorno(PAQUETES),
        "entorno": F.entorno(PAQUETES),
        "datos": {a: F.hash_archivo(proc / a) for a in ARCHIVOS_DATOS if (proc / a).exists()},
        "crudos_sha256": {p.name: sha256_archivo(p) for p in sorted(crudos.glob("*"))
                          if p.is_file()} if crudos.exists() else {},
        "notas_datos": notas_datos,
        "commit_codigo": _git(raiz, "rev-parse", "HEAD").stdout.strip() or None,
        "divisas": {d: pronosticos_divisa(vistas[d]) for d in DIVISAS},
    }
    carpeta.mkdir(parents=True, exist_ok=True)
    archivo.write_bytes((json.dumps(sello, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))
    if commit:
        rel = archivo.relative_to(raiz).as_posix()
        r = _git(raiz, "add", "--", rel)
        r = r if r.returncode else _git(raiz, "commit", "-m", f"Sello de pronósticos {hoy.isoformat()}",
                                        "--", rel)
        if r.returncode:
            raise RuntimeError(f"el sello se escribió pero el commit falló: {r.stderr.strip()}")
    return archivo


def leer_sellos(raiz) -> list[dict]:
    carpeta = Path(raiz) / CARPETA
    return [json.loads(p.read_text(encoding="utf-8")) for p in sorted(carpeta.glob("*.json"))]


@dataclass
class Puntaje:
    fecha_sello: str
    divisa: str
    h: int
    y: float
    crps: float
    crps_ref: float
    dentro90: bool
    dentro95: bool


def puntuar(sellos: list[dict], vistas: dict[str, Vista]) -> pd.DataFrame:
    """Una fila por (sello, divisa, h) con horizonte vencido: h observaciones de la divisa
    después del origen sellado."""
    from ..evaluacion.perdidas import crps_cuantiles
    filas = []
    for s in sellos:
        niv = np.array(s["niveles"])
        i90 = (int(np.flatnonzero(np.isclose(niv, 0.05))[0]), int(np.flatnonzero(np.isclose(niv, 0.95))[0]))
        i95 = (int(np.flatnonzero(np.isclose(niv, 0.025))[0]), int(np.flatnonzero(np.isclose(niv, 0.975))[0]))
        for d, info in s["divisas"].items():
            v = vistas[d]
            pos = v.fechas.searchsorted(pd.Timestamp(info["origen"]))
            if pos >= v.n or v.fechas[pos] != pd.Timestamp(info["origen"]):
                raise RuntimeError(f"{s['fecha_sello']}/{d}: el origen {info['origen']} ya no está en los datos")
            for hs, p in info["horizontes"].items():
                h = int(hs)
                if pos + h >= v.n:
                    continue
                y = float(v.logp[pos + h] - v.logp[pos])
                q, qr = np.array(p["q"])[None, :], np.array(p["q_referencia"])[None, :]
                filas.append(Puntaje(s["fecha_sello"], d, h, y,
                                     float(crps_cuantiles(np.array([y]), q, niv)[0]),
                                     float(crps_cuantiles(np.array([y]), qr, niv)[0]),
                                     bool(q[0, i90[0]] <= y <= q[0, i90[1]]),
                                     bool(q[0, i95[0]] <= y <= q[0, i95[1]])).__dict__)
    return pd.DataFrame(filas, columns=list(Puntaje.__dataclass_fields__))


def evaluar(raiz=".", vistas: dict[str, Vista] | None = None) -> Path:
    from ..reportes.fase2 import _f, tabla
    raiz = Path(raiz)
    sellos = leer_sellos(raiz)
    vistas = cargar_vistas(raiz) if vistas is None else vistas
    pt = puntuar(sellos, vistas)
    L = ["# Pronósticos sellados: evaluación prospectiva", "", AVISO, "",
         f"Sellos: {len(sellos)} (" + (", ".join(s["fecha_sello"] for s in sellos) or "ninguno") + "). "
         "Reglas en la sección 7 de docs/prerregistro_multidivisa.md: solo se puntúan horizontes "
         f"vencidos; la primera prueba formal es a {H_PRIMERA_PRUEBA} días con ≥ {MIN_SELLOS_PRUEBA} "
         "sellos vencidos; antes, solo conteos y descriptivos.", ""]
    filas = []
    for h in HORIZONTES_SELLO:
        g = pt[pt["h"] == h] if len(pt) else pt
        n_sellos = g["fecha_sello"].nunique() if len(g) else 0
        fila = [h, SELLADOS[h], n_sellos, len(g)]
        if n_sellos >= MIN_SELLOS_PRUEBA:
            fila += [_f(g["crps"].mean() / g["crps_ref"].mean(), 3), _f(g["dentro90"].mean(), 3),
                     _f(g["dentro95"].mean(), 3)]
        else:
            fila += ["—", "—", "—"]
        filas.append(fila)
    L += [tabla(pd.DataFrame(filas, columns=["h", "modelo sellado", "sellos vencidos", "n (sello × divisa)",
                                             f"CRPS/{REFERENCIA}", "cobertura 90 %", "cobertura 95 %"])), "",
          f"Las cifras aparecen solo con ≥ {MIN_SELLOS_PRUEBA} sellos vencidos en ese horizonte.", ""]
    if len(pt) and (pt["h"] == H_PRIMERA_PRUEBA).any() and \
            pt.loc[pt["h"] == H_PRIMERA_PRUEBA, "fecha_sello"].nunique() >= MIN_SELLOS_PRUEBA:
        from ..evaluacion.pruebas import diebold_mariano
        g = pt[pt["h"] == H_PRIMERA_PRUEBA].groupby("fecha_sello")[["crps", "crps_ref"]].mean()
        dm = diebold_mariano(g["crps"].to_numpy(), g["crps_ref"].to_numpy(), h=13)
        L += [f"## Prueba a {H_PRIMERA_PRUEBA} días", "",
              f"Diebold-Mariano unilateral sobre la media semanal de las siete divisas: t = {_f(dm.estadistico, 2)}, "
              f"p = {_f(dm.p_valor, 3)}, n = {len(g)} sellos. Los sellos semanales a 63 días se solapan "
              "(≈ 13 semanas por horizonte): varianza HAC con h = 13.", ""]
    salida = raiz / REPORTE
    salida.parent.mkdir(parents=True, exist_ok=True)
    salida.write_bytes("\n".join(L).encode("utf-8"))
    return salida
