"""M3, paso 7 del prompt: durante el desarrollo, ningún dato de las divisas nuevas con fecha
≥ 2020-01-01 existe en memoria (igual que `cargar_desarrollo` con la TRM).

Las pruebas con el archivo real solo miran fechas y conteos ANTERIORES al corte: no imprimen ni
comparan ningún valor de 2020 en adelante (regla de M1-M2).
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from laboratorio.backtest.datos_divisas import DIVISAS_NUEVAS, cargar_desarrollo_divisa
from laboratorio.backtest.particion import INICIO_PRUEBA_FINAL

RAIZ = Path(__file__).resolve().parents[1]
CORTE = pd.Timestamp(INICIO_PRUEBA_FINAL)


@pytest.mark.parametrize("divisa", DIVISAS_NUEVAS)
def test_ninguna_fecha_desde_el_corte_en_el_archivo_real(divisa):
    v = cargar_desarrollo_divisa(RAIZ, divisa)
    assert v.n > 1000
    assert v.fechas.max() < CORTE and v.externas.index.max() < CORTE
    assert v.fechas.is_monotonic_increasing and v.fechas.is_unique
    assert np.isnan(v.r[0]) and np.isfinite(v.logp).all()


def test_las_seis_divisas_nuevas_y_sin_usd():
    assert set(DIVISAS_NUEVAS) == {"EUR", "MXN", "JPY", "CNY", "CHF", "BRL"}
    with pytest.raises(ValueError):
        cargar_desarrollo_divisa(RAIZ, "USD")       # la TRM no se vuelve a evaluar


def _raiz_sintetica(tmp_path: Path) -> Path:
    """Copia mínima de data/processed con filas antes y después del corte."""
    proc = tmp_path / "data" / "processed"
    proc.mkdir(parents=True)
    fechas = pd.to_datetime(["2019-12-27", "2019-12-30", "2019-12-31", "2020-01-02", "2020-01-03"])
    filas = []
    for i, f in enumerate(fechas):
        filas.append((f, "EUR", 3700.0 + i, np.nan if i == 0 else 0.001, "flotacion"))
    pd.DataFrame(filas, columns=["fecha", "divisa", "cop_por_unidad", "ret_log", "regimen"]).to_csv(
        proc / "divisas.csv", index=False)
    pd.DataFrame({"fecha": fechas, "trm": 3300.0, "dias": 1, "ret_log": 0.0, "regimen": "flotacion",
                  "estres": ""}).to_csv(proc / "trm.csv", index=False)
    pd.DataFrame({"fecha": fechas, "brent_usd": 60.0, "dolar_amplio": 110.0,
                  "fed_funds": 1.5}).to_csv(proc / "externas_diario.csv", index=False)
    pd.DataFrame({"fecha": fechas, "politica": 4.25}).to_csv(proc / "tasas_diarias.csv", index=False)
    return tmp_path


def test_corta_al_leer_aunque_el_archivo_traiga_fechas_posteriores(tmp_path):
    v = cargar_desarrollo_divisa(_raiz_sintetica(tmp_path), "EUR")
    assert list(v.fechas) == list(pd.to_datetime(["2019-12-27", "2019-12-30", "2019-12-31"]))
    assert v.externas.index.max() < CORTE
    np.testing.assert_allclose(np.exp(v.logp), [3700.0, 3701.0, 3702.0])


def test_banda_marca_los_regimenes_sin_flotacion(tmp_path):
    raiz = _raiz_sintetica(tmp_path)
    p = raiz / "data" / "processed" / "divisas.csv"
    df = pd.read_csv(p)
    df.loc[0, "regimen"], df.loc[1, "regimen"] = "banda_cop", "fijo"
    df.to_csv(p, index=False)
    v = cargar_desarrollo_divisa(raiz, "EUR")
    assert list(v.banda) == [True, True, False]
