"""M3 (Vektor FX): constantes del prerregistro multidivisa y corrida de desarrollo (< 2020).

Todo lo fijado aquí está escrito en `docs/prerregistro_multidivisa.md` (secciones 3, 5 y 6). La
corrida de desarrollo usa `cargar_desarrollo_divisa` (corta < 2020-01-01 al leer) y el mismo
`ejecucion.correr_uno` de la TRM: mismo protocolo de origen móvil, reajuste y embargo.

  PYTHONPATH=src python -m laboratorio.backtest desarrollo_divisas [DIVISA ...]

Resultados en runs/desarrollo_divisas/<DIVISA>/<modelo>.csv.gz + .json.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from .catalogo import FABRICAS
from .corredor import primer_origen
from .datos_divisas import DIVISAS_NUEVAS, cargar_desarrollo_divisa
from .ejecucion import correr_uno, hash_archivo
from .particion import INICIO_DESARROLLO

# Sección 3: catálogo reducido y cerrado (mismos hiperparámetros que la prueba final).
MODELOS = ("caminata_aleatoria", "sim_hist_pond", "ewma_0.94", "bootstrap_est",
           "bootstrap_est_filtrado", "gjr_t", "lightgbm_cuantiles")
CATALOGO = {m: FABRICAS[m] for m in MODELOS}

# Sección 5: una hipótesis por divisa, todas a h = 1, una familia con Holm.
H_CONFIRMATORIO = 1
CANDIDATO = "lightgbm_cuantiles"
LINEA_BASE = "sim_hist_pond"
ALFA = 0.05

# Sección 6: canasta fija (pesos en COP el día del origen, sin rebalanceo).
CANASTA = {"USD": 1 / 3, "EUR": 1 / 3, "MXN": 1 / 3}
HORIZONTES_CANASTA = (21, 63)
MOTOR_PRINCIPAL = "bootstrap_est_filtrado"
MOTOR_SENSIBILIDAD = "bootstrap_est"
NOMINAL_CANASTA = 0.95

# Sección 2: el desarrollo empieza en 2005-01-03 o en la flotación de la divisa si es posterior.
INICIO_FLOTACION = {"CNY": "2005-07-22"}

SALIDA_DESARROLLO = Path("runs") / "desarrollo_divisas"


def inicio_divisa(divisa: str) -> str:
    return max(INICIO_DESARROLLO, INICIO_FLOTACION.get(divisa, INICIO_DESARROLLO))


def correr_desarrollo(raiz: Path, divisas=DIVISAS_NUEVAS, modelos=MODELOS, forzar: bool = False) -> None:
    for d in divisas:
        vista = cargar_desarrollo_divisa(raiz, d)
        primero = primer_origen(vista, inicio_divisa(d))
        out = raiz / SALIDA_DESARROLLO / d
        extra = {"divisa": d, "inicio_origenes": inicio_divisa(d),
                 "hash_divisas_csv": hash_archivo(raiz / "data/processed/divisas.csv")}
        for m in modelos:
            print(f"[{d}] ", end="", flush=True)
            correr_uno(m, CATALOGO, vista, out, raiz, forzar=forzar, primero=primero, extra=extra)


def tabla_desarrollo(raiz: Path) -> pd.DataFrame:
    """CRPS medio por divisa, modelo y horizonte en el desarrollo (solo < 2020)."""
    from ..evaluacion.perdidas import crps_cuantiles
    from .particion import NIVELES
    filas = []
    for d in DIVISAS_NUEVAS:
        for m in MODELOS:
            p = raiz / SALIDA_DESARROLLO / d / f"{m}.csv.gz"
            if not p.exists():
                continue
            df = pd.read_csv(p)
            q = df[[c for c in df.columns if c.startswith("q_")]].to_numpy()
            df["crps"] = crps_cuantiles(df["y"].to_numpy(), q, NIVELES)
            for h, g in df.groupby("h"):
                filas.append({"divisa": d, "modelo": m, "h": int(h), "crps": g["crps"].mean(),
                              "n": len(g)})
    return pd.DataFrame(filas)
