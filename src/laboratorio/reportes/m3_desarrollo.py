"""Reporte del desarrollo multidivisa (reports/m3_desarrollo.md): SOLO datos anteriores a 2020.

  PYTHONPATH=src python -m laboratorio.reportes.m3_desarrollo

Muestra, por divisa, el CRPS relativo a `sim_hist_pond` de los siete modelos en cada horizonte y
la comparación de las hipótesis (h = 1, `lightgbm_cuantiles` contra `sim_hist_pond`) con
Diebold-Mariano y Holm entre las seis. Estas cifras **no cambian las hipótesis**, que se fijaron
antes de calcularlas (prerregistro multidivisa, pregunta 9): solo dicen qué esperar.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from ..backtest.datos_divisas import DIVISAS_NUEVAS
from ..backtest.multidivisa import LINEA_BASE, MODELOS, SALIDA_DESARROLLO
from ..backtest.particion import HORIZONTES, INICIO_PRUEBA_FINAL
from .fase2 import _f, _p, cargar, crps_por_origen, tabla
from .prueba_multidivisa import AVISO, confirmar_familia

REPORTE = Path("reports") / "m3_desarrollo.md"


def generar(raiz: str | Path = ".") -> Path:
    raiz = Path(raiz)
    res_d = {}
    for d in DIVISAS_NUEVAS:
        res, _ = cargar(raiz / SALIDA_DESARROLLO / d)
        faltan = [m for m in MODELOS if m not in res]
        if faltan:
            raise FileNotFoundError(f"{d}: faltan {faltan} en el desarrollo")
        for m, df in res.items():
            if str(df["fecha"].max())[:10] >= INICIO_PRUEBA_FINAL:
                raise RuntimeError(f"{d}/{m}: hay orígenes desde 2020; no es desarrollo")
        res_d[d] = res
    conf = confirmar_familia(res_d)
    L = ["# M3 · Desarrollo multidivisa (solo datos anteriores a 2020-01-01)", "", AVISO, "",
         "Backtest de origen móvil de los siete modelos del catálogo cerrado sobre X/COP, con el "
         "protocolo de la TRM (`backtest/particion.py`): orígenes desde 2005-01-03 (CNY: desde "
         "2005-07-22), reajuste 21 (LightGBM 63), embargo 63, ventana expansiva. Ningún dato desde "
         "2020-01-01 se cargó (`cargar_desarrollo_divisa`, con prueba).", "",
         "**Estas cifras no cambian las hipótesis**: se fijaron antes de calcularlas (prerregistro "
         "multidivisa, sección 5 y pregunta 9).", "",
         "## Comparación de las hipótesis en desarrollo (h = 1)", "",
         tabla(pd.DataFrame([[r.divisa, _f(r.relativo, 3), _f(r.dm_t, 2), _p(r.p), _p(r.p_holm), r.n,
                              "mejor" if r.exito else "sin evidencia"]
                             for r in conf.itertuples()],
                            columns=["divisa", "CRPS lightgbm/base", "t (HLN)", "p", "p (Holm, 6)",
                                     "n", "en desarrollo"])), ""]
    for h in HORIZONTES:
        filas = []
        for d, res in res_d.items():
            cb = float(crps_por_origen(res[LINEA_BASE], h).mean())
            filas.append([d] + [_f(float(crps_por_origen(res[m], h).mean()) / cb, 3) for m in MODELOS])
        L += [f"## CRPS relativo a `{LINEA_BASE}`, h = {h}", "",
              tabla(pd.DataFrame(filas, columns=["divisa", *MODELOS])), ""]
    n = {d: int(res_d[d][LINEA_BASE].query("h==1")["origen"].nunique()) for d in res_d}
    L += ["Orígenes por divisa (h = 1): " + ", ".join(f"{d} {k}" for d, k in n.items()) + ".", "",
          "Valores < 1 = menor error que la línea base. Descriptivo: sin pruebas formales salvo la "
          "tabla de h = 1, que solo anticipa qué esperar de la evaluación retrospectiva.", ""]
    salida = raiz / REPORTE
    salida.parent.mkdir(parents=True, exist_ok=True)
    salida.write_bytes("\n".join(L).encode("utf-8"))
    return salida


if __name__ == "__main__":
    print(generar())
