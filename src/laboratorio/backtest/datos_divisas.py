"""M3 (Vektor FX): datos de desarrollo de las seis divisas nuevas frente al peso.

`cargar_desarrollo_divisa` es el equivalente de `datos.cargar_desarrollo` para X/COP: corta al
leer en INICIO_PRUEBA_FINAL (2020-01-01), así que durante el desarrollo ningún dato de las
divisas nuevas desde esa fecha existe en memoria (prompt, M3 paso 7; hay prueba).

La serie evaluada es X/COP (pesos por unidad de la divisa), tal como está en
`data/processed/divisas.csv`: sin relleno; el rendimiento se mide entre filas consecutivas de la
divisa. Las externas son las mismas de la TRM (lectura por defecto del borrador del prerregistro
multidivisa, preguntas 2 y 4).

`banda` marca los regímenes sin libre flotación conocidos en tiempo real: la banda colombiana
(`banda_cop`), la banda de la divisa (`banda`) y el tipo fijo (`fijo`). El piso suizo (`piso`) y
la flotación administrada del yuan cuentan como cotización (decisión de M2). Provisional hasta
cerrar el prerregistro multidivisa (pregunta 11 del borrador).
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from .datos import Vista
from .particion import INICIO_PRUEBA_FINAL

DIVISAS_NUEVAS = ("EUR", "MXN", "JPY", "CNY", "CHF", "BRL")
REGIMENES_SIN_FLOTACION = ("banda_cop", "banda", "fijo")


def cargar_desarrollo_divisa(raiz: str | Path, divisa: str,
                             corte: str = INICIO_PRUEBA_FINAL) -> Vista:
    """Vista de X/COP con SOLO filas anteriores a `corte` (desarrollo). Corta al leer."""
    return vista_divisa(raiz, divisa, corte)


def vista_divisa(raiz: str | Path, divisa: str, corte: str | None, proc: str | Path | None = None) -> Vista:
    """Vista de X/COP. Con `corte`, solo filas anteriores (y error si quedara alguna posterior).
    Sin corte (None) entrega toda la historia: solo la llama `final_divisas.cargar_prueba_divisa`,
    después de verificar el prerregistro multidivisa, y los pronósticos sellados (con `proc` =
    data/al_dia/processed)."""
    if divisa not in DIVISAS_NUEVAS:
        raise ValueError(f"{divisa}: solo las divisas nuevas {DIVISAS_NUEVAS}; la TRM no se reevalúa")
    proc = Path(raiz) / "data" / "processed" if proc is None else Path(proc)
    c = pd.Timestamp(corte) if corte is not None else None
    df = pd.read_csv(proc / "divisas.csv", parse_dates=["fecha"],
                     usecols=["fecha", "divisa", "cop_por_unidad", "regimen"])
    df = df[df["divisa"] == divisa]
    trm = pd.read_csv(proc / "trm.csv", parse_dates=["fecha"], index_col="fecha",
                      usecols=["fecha", "estres"])
    ext = pd.read_csv(proc / "externas_diario.csv", parse_dates=["fecha"], index_col="fecha")
    tas = pd.read_csv(proc / "tasas_diarias.csv", parse_dates=["fecha"], index_col="fecha")
    externas = pd.concat([ext[["brent_usd", "dolar_amplio", "fed_funds"]], tas[["politica"]]],
                         axis=1, sort=True)
    if c is not None:
        df, trm, externas = df[df["fecha"] < c], trm[trm.index < c], externas[externas.index < c]
    df = df.set_index("fecha").sort_index()
    if c is not None and (df.index.max() >= c or trm.index.max() >= c or externas.index.max() >= c):
        raise RuntimeError("fuga: datos posteriores al corte de la prueba")
    if not df.index.is_unique:
        raise ValueError(f"{divisa}: fechas repetidas en divisas.csv")
    logp = np.log(df["cop_por_unidad"].to_numpy(dtype=float))
    r = np.concatenate([[np.nan], np.diff(logp)])
    estres = trm["estres"].reindex(df.index).fillna("").to_numpy()
    banda = df["regimen"].isin(REGIMENES_SIN_FLOTACION).to_numpy()
    return Vista(df.index, logp, r, banda, estres, externas)
