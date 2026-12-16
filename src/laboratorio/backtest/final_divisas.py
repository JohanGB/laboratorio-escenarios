"""Evaluación retrospectiva multidivisa (M3, Vektor FX): una sola corrida, atada a
docs/prerregistro_multidivisa.md y a la etiqueta `prerregistro-multidivisa`.

  PYTHONPATH=src python -m laboratorio.backtest multidivisa --hashes
  PYTHONPATH=src python -m laboratorio.backtest multidivisa --verificar
  PYTHONPATH=src python -m laboratorio.backtest multidivisa             (corre; UNA sola vez)

Reutiliza el candado de `final.py` (mismas funciones, con los parámetros de este módulo): hashes
de código, datos y entorno (que aquí incluye scikit-learn), prerregistro idéntico al del commit
etiquetado, `src/` y `data/` limpios, INICIADA.json antes de leer datos, HECHO.json con el
SHA-256 de cada resultado y ninguna cifra en la salida del comando.

Evalúa las seis divisas nuevas (X/COP) desde 2020-01-01; USD/COP no se reevalúa. Además, la
cobertura del 95 % de la canasta fija 1/3 USD, 1/3 EUR, 1/3 MXN a 21 y 63 días con el motor
conjunto (variante filtrada principal, `bootstrap_est` sensibilidad y bloque «mediana»).
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from . import final as F
from .catalogo import FABRICAS_LARGOS
from .datos import Vista
from .datos_divisas import DIVISAS_NUEVAS, vista_divisa
from .ejecucion import _cache_coincide, correr_uno, sha256_archivo
from .multidivisa import (CANASTA, CATALOGO, HORIZONTES_CANASTA, MODELOS, MOTOR_PRINCIPAL,
                          MOTOR_SENSIBILIDAD)
from .particion import INICIO_PRUEBA_FINAL

# ---- Fijado por el prerregistro multidivisa (dentro del hash del código) ---------------------------
PRERREGISTRO = Path("docs") / "prerregistro_multidivisa.md"
ETIQUETA = "prerregistro-multidivisa"
PREFIJO_ADENDA = "prerregistro-multidivisa-adenda-"
ARCHIVOS_DATOS = ("divisas.csv", "trm.csv", "externas_diario.csv", "tasas_diarias.csv")
PAQUETES = F.PAQUETES + ("scikit-learn",)
MODELOS_LARGOS = tuple(m for m in MODELOS if m in FABRICAS_LARGOS)    # sin lightgbm_cuantiles
CATALOGO_LARGO = {m: FABRICAS_LARGOS[m] for m in MODELOS_LARGOS}
SALIDA = Path("runs") / "prueba_multidivisa"
SALIDA_LARGO = Path("runs") / "prueba_multidivisa_largo"
REPORTE = Path("reports") / "prueba_multidivisa.md"
CANASTA_SIMS = 10_000
CANASTA_SEMILLA = 20240501
# (nombre de la variante, motor, regla de bloque)
VARIANTES_CANASTA = (("filtrada", MOTOR_PRINCIPAL, "trm"),
                     ("sin filtrar", MOTOR_SENSIBILIDAD, "trm"),
                     ("filtrada, bloque mediana", MOTOR_PRINCIPAL, "mediana"))

CFG = dict(prerregistro=PRERREGISTRO, archivos=ARCHIVOS_DATOS, paquetes=PAQUETES,
           etiqueta=ETIQUETA, prefijo=PREFIJO_ADENDA)


def hashes_actuales(raiz=".", dir_src=None) -> dict[str, str]:
    return F.hashes_actuales(raiz, dir_src, ARCHIVOS_DATOS, PAQUETES)


def verificar(raiz=".", dir_src=None) -> dict[str, str]:
    return F.verificar_prerregistro(raiz, dir_src, **CFG)


def verificar_git(raiz=".") -> dict[str, str]:
    return F.verificar_git(raiz, PRERREGISTRO, ETIQUETA, PREFIJO_ADENDA)


def cargar_prueba_divisa(raiz, divisa: str, dir_src=None) -> tuple[Vista, int]:
    """(vista con TODA la historia de X/COP, índice del primer origen ≥ 2020-01-01).
    Verifica el prerregistro multidivisa antes de leer un solo dato."""
    verificar(raiz, dir_src)
    vista = vista_divisa(raiz, divisa, corte=None)
    primero = int(vista.fechas.searchsorted(pd.Timestamp(INICIO_PRUEBA_FINAL)))
    if primero >= vista.n:
        raise RuntimeError(f"{divisa}: no hay datos posteriores al corte")
    return vista, primero


def cargar_niveles_canasta(raiz, dir_src=None) -> pd.DataFrame:
    """Divisas.csv completo (formato largo) para el motor conjunto. Verifica antes de leer."""
    verificar(raiz, dir_src)
    return pd.read_csv(Path(raiz) / "data" / "processed" / "divisas.csv", parse_dates=["fecha"])


# ---- canasta --------------------------------------------------------------------------------------
def rendimiento_canasta(acum: np.ndarray, pesos: np.ndarray) -> np.ndarray:
    """Log-rendimiento de una canasta comprada con pesos `pesos` (en COP) y sin rebalanceo:
    ln Σ w_i·exp(r_i). `acum[..., i]` = log-rendimiento acumulado de cada divisa."""
    return np.log(np.exp(acum) @ pesos)


def evaluar_canasta(df: pd.DataFrame, primer_fecha=INICIO_PRUEBA_FINAL,
                    horizontes=HORIZONTES_CANASTA, variantes=VARIANTES_CANASTA,
                    sims: int = CANASTA_SIMS, semilla: int = CANASTA_SEMILLA,
                    pesos: dict[str, float] = CANASTA) -> pd.DataFrame:
    """Una fila por (variante, origen, h): realizado y cuantiles 2,5/5/95/97,5 % de la canasta.

    Orígenes: fechas comunes a las divisas de la canasta desde `primer_fecha` hasta la última que
    deja h_max fechas comunes después (embargo). La simulación en cada origen usa solo datos
    hasta el origen (`simular_conjunto(origen=…)`).
    """
    from ..motor.conjunto import simular_conjunto, vistas_divisas
    divisas = tuple(pesos)
    w = np.array([pesos[d] for d in divisas])
    vistas = vistas_divisas(df)
    niv = (df[df["divisa"].isin(divisas)].pivot(index="fecha", columns="divisa", values="cop_por_unidad")
           [list(divisas)].dropna().sort_index())
    logn = np.log(niv.to_numpy())
    hmax = max(horizontes)
    i0 = int(niv.index.searchsorted(pd.Timestamp(primer_fecha)))
    filas = []
    for nombre, motor, bloque in variantes:
        for t in range(i0, len(niv) - hmax):
            s = simular_conjunto(vistas, divisas, motor=motor, sims=sims, semilla=semilla,
                                 largo=hmax, origen=niv.index[t], bloque=bloque)
            if s.muestra_hasta != str(niv.index[t].date()):
                raise RuntimeError(f"origen desalineado en {niv.index[t].date()}")
            for h in horizontes:
                sim = rendimiento_canasta(s.acum[h - 1], w)
                y = float(rendimiento_canasta((logn[t + h] - logn[t])[None, :], w)[0])
                q = np.quantile(sim, [0.025, 0.05, 0.95, 0.975])
                filas.append({"variante": nombre, "motor": motor, "bloque": bloque, "origen": t,
                              "fecha": niv.index[t], "h": h, "y": y, "q_0.025": q[0], "q_0.05": q[1],
                              "q_0.95": q[2], "q_0.975": q[3]})
    return pd.DataFrame(filas)


# ---- corrida única --------------------------------------------------------------------------------
def sha256_resultados(raiz: Path) -> dict[str, str]:
    archivos = [p for carpeta in (SALIDA, SALIDA_LARGO) if (raiz / carpeta).exists()
                for p in (raiz / carpeta).rglob("*") if p.is_file() and p.name != "HECHO.json"]
    figs = raiz / REPORTE.parent / "figs"
    archivos += [p for p in [raiz / REPORTE, *sorted(figs.glob("prueba_multidivisa_*"))] if p.exists()]
    return {p.relative_to(raiz).as_posix(): sha256_archivo(p)
            for p in sorted(archivos, key=lambda p: p.relative_to(raiz).as_posix())}


def correr_multidivisa(raiz=".", dir_src=None, divisas=DIVISAS_NUEVAS, catalogo=None,
                       catalogo_largo=None, variantes=VARIANTES_CANASTA, sims: int = CANASTA_SIMS,
                       reps_mcs: int | None = None) -> Path:
    """Corre la evaluación retrospectiva completa y escribe el reporte. Una sola vez.
    `divisas`, `catalogo`, `catalogo_largo`, `variantes`, `sims` y `reps_mcs` existen solo para
    las pruebas con datos sintéticos; el comando usa siempre los fijados arriba."""
    from ..reportes.prueba_multidivisa import generar
    raiz = Path(raiz)
    hecho = raiz / SALIDA / "HECHO.json"
    if hecho.exists():
        raise RuntimeError(f"la evaluación multidivisa ya se corrió ({hecho}); no se repite. "
                           "Cualquier cálculo nuevo es «análisis posterior (no confirmatorio)».")
    hashes = verificar(raiz, dir_src)                     # hashes y git; todavía sin leer datos
    commits = {**verificar_git(raiz), "commit_head": F._git(raiz, "rev-parse", "HEAD").stdout.strip()}
    inicio = F.registrar_inicio(raiz, hashes, commits, salida=SALIDA, etiqueta=ETIQUETA,
                                prefijo=PREFIJO_ADENDA, prerregistro=PRERREGISTRO, paquetes=PAQUETES)
    cat = CATALOGO if catalogo is None else catalogo
    cat_l = CATALOGO_LARGO if catalogo_largo is None else catalogo_largo
    for d in divisas:
        vista, primero = cargar_prueba_divisa(raiz, d, dir_src)
        extra = {"prueba_multidivisa": True, "divisa": d, **hashes}
        for nombre in cat:
            print(f"[{d}] ", end="", flush=True)
            correr_uno(nombre, cat, vista, raiz / SALIDA / d, raiz, primero=primero, extra=extra,
                       exigir=extra, silencioso=True)
        for nombre in cat_l:
            print(f"[{d}, largo] ", end="", flush=True)
            correr_uno(nombre, cat_l, vista, raiz / SALIDA_LARGO / d, raiz, largo=True,
                       primero=primero, extra=extra, exigir=extra, silencioso=True)
    archivo_canasta = raiz / SALIDA / "canasta.csv.gz"
    meta_canasta = raiz / SALIDA / "canasta.json"
    if not (archivo_canasta.exists() and _cache_coincide(meta_canasta, hashes)):
        meta_canasta.unlink(missing_ok=True)
        df = cargar_niveles_canasta(raiz, dir_src)
        evaluar_canasta(df, variantes=variantes, sims=sims).to_csv(archivo_canasta, index=False,
                                                                   compression="gzip")
        meta_canasta.write_text(json.dumps({"canasta": CANASTA, "sims": sims,
                                            "semilla": CANASTA_SEMILLA, **hashes}, indent=2,
                                           ensure_ascii=False), encoding="utf-8")
    print("canasta: lista", flush=True)
    kw = {} if reps_mcs is None else {"reps_mcs": reps_mcs}
    salida = generar(raiz, divisas=divisas, **kw)
    hecho.write_text(json.dumps({"iniciada": inicio["iniciada"], "terminada": F._ahora(),
                                 "reanudaciones": len(inicio["reanudaciones"]),
                                 "divisas": list(divisas), "modelos": list(cat),
                                 "modelos_largos": list(cat_l), **commits, **hashes,
                                 "sha256": sha256_resultados(raiz)},
                                indent=2, ensure_ascii=False), encoding="utf-8")
    return salida


def main(raiz: Path, solo_verificar: bool = False, solo_hashes: bool = False) -> None:
    if solo_hashes:
        for k, v in hashes_actuales(raiz).items():
            print(f"- `{k}`: `{v}`")
        print("Entorno: " + ", ".join(f"{k} {v}" for k, v in F.entorno(PAQUETES).items()) + ".")
        return
    hashes = verificar(raiz)
    print("prerregistro multidivisa verificado:")
    for k, v in hashes.items():
        print(f"  {k}: {v}")
    vigente = verificar_git(raiz)
    print(f"  commit etiquetado «{vigente['etiqueta']}»: {vigente['commit_prerregistro']}")
    if solo_verificar:
        return
    print(correr_multidivisa(raiz))
