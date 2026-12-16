"""Reporte de la evaluación retrospectiva multidivisa (reports/prueba_multidivisa.md).

Lo escribe `backtest.final_divisas.correr_multidivisa` al terminar. Contenido fijo (sección 8 de
docs/prerregistro_multidivisa.md):
1. Declaraciones: evaluación retrospectiva «parcialmente vista» y lo visto antes de la corrida.
2. Las seis pruebas confirmatorias (h = 1, `lightgbm_cuantiles` contra `sim_hist_pond`),
   Diebold-Mariano unilateral, Holm entre las seis, α = 0,05.
3. Canasta 1/3 USD, 1/3 EUR, 1/3 MXN: cobertura del 95 % a 21 y 63 días con n efectivo, en las
   tres variantes del motor conjunto. Descriptiva.
4. Por divisa: CRPS y coberturas por horizonte (con covid 2020 y estrés 2022 aparte), VaR en dos
   colas, MCS, Basilea, ES/Z2, PIT, dirección y 126/252 con n efectivo. Descriptivo.
No hay ninguna cifra que dependa de una elección hecha después de ver los resultados.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from ..backtest.corredor import resumen
from ..backtest.datos_divisas import DIVISAS_NUEVAS
from ..backtest.final_divisas import REPORTE, SALIDA, SALIDA_LARGO, VARIANTES_CANASTA
from ..backtest.multidivisa import (ALFA, CANASTA, CANDIDATO, H_CONFIRMATORIO,
                                    HORIZONTES_CANASTA, LINEA_BASE, NOMINAL_CANASTA)
from ..backtest.particion import HORIZONTES, INICIO_PRUEBA_FINAL
from ..evaluacion.cobertura import cobertura_n_efectivo
from ..evaluacion.mcs import REPS_MCS
from ..evaluacion.pruebas import diebold_mariano, holm
from .fase2 import _f, _p, cargar, crps_por_origen, pruebas_var, tabla
from .pruebas_f2 import secciones

AVISO = ("No es asesoría financiera; los rangos describen incertidumbre estadística, no promesas.")
EPISODIOS = ("covid_2020", "estres_2022")


def confirmar_familia(res_por_divisa: dict[str, dict[str, pd.DataFrame]], alfa: float = ALFA,
                      h: int = H_CONFIRMATORIO, candidato: str = CANDIDATO,
                      base: str = LINEA_BASE) -> pd.DataFrame:
    """Una fila por divisa: CRPS del candidato y de la base a h, DM unilateral, Holm entre todas.
    Éxito ⇔ CRPS del candidato menor Y p de Holm < alfa."""
    filas = []
    for d, res in res_por_divisa.items():
        for m in (candidato, base):
            if m not in res:
                raise RuntimeError(f"{d}: falta el resultado de {m}: la lista de modelos es cerrada")
        a, b = crps_por_origen(res[candidato], h), crps_por_origen(res[base], h)
        if not a.index.equals(b.index):
            raise RuntimeError(f"{d}: orígenes distintos entre {candidato} y {base}")
        dm = diebold_mariano(a.to_numpy(), b.to_numpy(), h=h)
        filas.append({"divisa": d, "crps": float(a.mean()), "crps_base": float(b.mean()),
                      "relativo": float(a.mean() / b.mean()), "dm_t": dm.estadistico,
                      "p": dm.p_valor, "n": len(a)})
    df = pd.DataFrame(filas)
    df["p_holm"] = holm(df["p"].to_numpy())
    df["exito"] = (df["relativo"] < 1) & (df["p_holm"] < alfa)
    return df


def cobertura_canasta(can: pd.DataFrame) -> pd.DataFrame:
    filas = []
    for (variante, h), g in can.groupby(["variante", "h"], sort=False):
        c = cobertura_n_efectivo(g["y"].to_numpy(), g["q_0.025"].to_numpy(), g["q_0.975"].to_numpy(),
                                 NOMINAL_CANASTA, int(h))
        c90 = cobertura_n_efectivo(g["y"].to_numpy(), g["q_0.05"].to_numpy(), g["q_0.95"].to_numpy(),
                                   0.90, int(h))
        filas.append({"variante": variante, "h": int(h), "cob90": c90["cobertura"], **c})
    return pd.DataFrame(filas)


def _seccion_divisa(d: str, res: dict, meta: dict, res_largo: dict, directorio: Path,
                    salida: Path, reps_mcs: int) -> list[str]:
    L = [f"## {d}/COP (descriptivo)", ""]
    res_sum = {m: resumen(df, episodios=True) for m, df in res.items()}
    for h in HORIZONTES:
        cb = float(crps_por_origen(res[LINEA_BASE], h).mean())
        filas = []
        for m in res:
            r = res_sum[m].query(f"h=={h} and grupo=='todo'").iloc[0]
            filas.append([m, _f(100 * r.crps, 4), _f(r.crps / cb, 3), _f(r.cob90, 3), _f(r.cob95, 3),
                          _f(r.cob98, 3)])
        filas.sort(key=lambda f: float(f[1]))
        L += [f"### {d}, h = {h}", "",
              tabla(pd.DataFrame(filas, columns=["modelo", "CRPS", f"CRPS/{LINEA_BASE}", "cob90",
                                                 "cob95", "cob98"])), ""]
        grupos = ["normal", *EPISODIOS]
        filas = []
        for m in res:
            s = res_sum[m].query(f"h=={h}").set_index("grupo")
            fila = [m]
            for g in grupos:
                fila += ([_f(100 * s.loc[g, "crps"], 4), _f(s.loc[g, "cob95"], 3)] if g in s.index
                         else ["—", "—"])
            filas.append(fila)
        n_g = res_sum[next(iter(res))].query(f"h=={h}").set_index("grupo")["n"]
        L += ["Por episodio:", "",
              tabla(pd.DataFrame(filas, columns=["modelo"] + [f"{x} {g}" for g in grupos
                                                              for x in ("CRPS", "cob95")])), "",
              "n por grupo: " + ", ".join(f"{g} = {int(n_g[g]) if g in n_g.index else 0}"
                                          for g in grupos), ""]
    L += [f"### {d}: VaR al 95 % y 99 % en ambas colas, h = 1 (Kupiec y Christoffersen)", "",
          "Cola inf = caída de la divisa frente al peso; sup = alza.", ""]
    filas = [[m, cola, _f(tasa, 4), _p(puc), _p(pind), _p(pcc)]
             for m in res for cola, (tasa, puc, pind, pcc) in pruebas_var(res[m]).items()]
    L += [tabla(pd.DataFrame(filas, columns=["modelo", "cola", "tasa", "p_uc", "p_ind", "p_cc"])), ""]
    sec = secciones(res, meta, directorio / "cola", res_largo, salida.parent / "figs",
                    reps_mcs=reps_mcs, nombre_fig=f"prueba_multidivisa_{d}_pit.png")
    # Las secciones compartidas usan títulos de nivel 2: aquí van dentro de la divisa.
    L += [("#" + x if x.startswith("## ") else x) for x in sec]
    return L


def generar(raiz: str | Path = ".", divisas=DIVISAS_NUEVAS, salida: str | Path | None = None,
            reps_mcs: int = REPS_MCS) -> Path:
    raiz = Path(raiz)
    salida = Path(salida) if salida else raiz / REPORTE
    res_d, meta_d, largo_d = {}, {}, {}
    for d in divisas:
        res, meta = cargar(raiz / SALIDA / d)
        if not res:
            raise FileNotFoundError(f"sin resultados de {d}")
        ej = next(iter(res.values()))
        if str(ej["fecha"].min())[:10] < INICIO_PRUEBA_FINAL:
            raise RuntimeError(f"{d}: hay orígenes de desarrollo; no es la evaluación multidivisa")
        res_d[d], meta_d[d] = res, meta
        dl = raiz / SALIDA_LARGO / d
        largo_d[d] = cargar(dl)[0] if dl.exists() else {}
    md = next(iter(next(iter(meta_d.values())).values()), {})
    conf = confirmar_familia(res_d)
    can = pd.read_csv(raiz / SALIDA / "canasta.csv.gz", parse_dates=["fecha"])
    cc = cobertura_canasta(can)
    import json
    sims = json.loads((raiz / SALIDA / "canasta.json").read_text(encoding="utf-8"))["sims"]

    L = ["# Evaluación retrospectiva multidivisa (Vektor FX, M3; una sola corrida, prerregistrada)", "",
         AVISO, "",
         "Distribuciones de pronóstico del rendimiento logarítmico de X/COP (pesos por unidad de la "
         "divisa) para " + ", ".join(divisas) + ".", "",
         "## Declaraciones", "",
         "- **Evaluación retrospectiva parcialmente vista**: la TRM del periodo ya se conocía y de "
         "las divisas nuevas se vieron los datos listados en la sección 1 del prerregistro "
         "multidivisa (docs/prerregistro_multidivisa.md).",
         "- X/COP = TRM × (USD por X): la mitad de cada cruce es la TRM de 2020 en adelante, ya vista "
         "entera en el análisis exploratorio, el caso «compra de dólares» y la prueba final.",
         "- USD/COP no se reevalúa aquí: su prueba final ya se hizo (reports/prueba_final.md) y su "
         "conclusión no se reinterpreta.",
         "- Estos datos no se usaron para elegir ni ajustar ningún modelo. Este reporte contiene "
         "exactamente lo fijado en el prerregistro multidivisa; cualquier cálculo posterior es "
         "«análisis posterior (no confirmatorio)».",
         f"- Hash del código: {md.get('hash_codigo', '—')}. Hash de entorno: "
         f"{md.get('hash_entorno', '—')}. Hash de divisas.csv: {md.get('hash_divisas_csv', '—')}.", ""]
    L += ["## Pruebas confirmatorias (familia de seis, h = 1)", "",
          f"Una hipótesis por divisa, fijada antes de abrir los datos: `{CANDIDATO}` tiene menor CRPS "
          f"que `{LINEA_BASE}` a 1 día. Diebold-Mariano unilateral (HAC, corrección HLN); las seis "
          "forman una familia y se ajustan por Holm. **Éxito** = CRPS menor y p de Holm < "
          + f"{ALFA:.2f}".replace(".", ",") + ". Cualquier otro resultado es «no confirmado».", "",
          tabla(pd.DataFrame([[r.divisa, _f(100 * r.crps, 4), _f(100 * r.crps_base, 4),
                               _f(r.relativo, 3), _f(r.dm_t, 2), _p(r.p), _p(r.p_holm), r.n,
                               "**ÉXITO**" if r.exito else "**no confirmado**"]
                              for r in conf.itertuples()],
                             columns=["divisa", "CRPS", "CRPS base", "CRPS/base", "t (HLN)", "p",
                                      "p (Holm)", "n", "resultado"])), "",
          "«Éxito» solo dice que el error promedio fue menor; no dice nada de las colas. Lo escrito "
          "antes de abrir los datos: éxito plausible en MXN y BRL; EUR, CHF y JPY (reserva o refugio) "
          "pueden no confirmar; CNY se parece a la TRM. Un resultado mixto no es un fracaso.", ""]
    pesos = ", ".join(f"{_f(w, 3)} {d}" for d, w in CANASTA.items())
    L += ["## Motor conjunto: cobertura de la canasta (descriptiva)", "",
          f"Canasta fija en pesos ({pesos}), comprada en cada origen y sin rebalanceo. Cobertura del "
          "intervalo del 95 % (y del 90 %) del rendimiento a " + " y ".join(str(h) for h in HORIZONTES_CANASTA)
          + " días, en cada origen común desde 2020-01-01, con " + f"{sims:,}".replace(",", ".")
          + " trayectorias por origen. "
          "Intervalo binomial exacto con **n efectivo = n/h**. No hay aprobado ni rechazado; a 63 "
          "días la advertencia de pocas ventanas va siempre.", "",
          tabla(pd.DataFrame([[r.variante, r.h, _f(r.cobertura, 3), _f(r.cob90, 3), r.n, r.n_efectivo,
                               f"{_f(r.ic_inf, 2)} – {_f(r.ic_sup, 2)}",
                               "sí" if r.compatible else "**no**",
                               (f"**siempre** (n ef. = {r.n_efectivo})" if r.h >= 63 else
                                "no hace falta" if r.compatible else "**sí: 0,95 quedó fuera**")]
                              for r in cc.itertuples()],
                             columns=["variante", "h", "cobertura 95 %", "cobertura 90 %", "n",
                                      "n efectivo", "IC 95 % (n ef.)", "compatible con 0,95",
                                      "advertencia"])), "",
          "Variantes: " + "; ".join(f"«{n}» = `{m}` con bloque «{b}»" for n, m, b in VARIANTES_CANASTA)
          + ". La filtrada es la principal; las otras dos son sensibilidad y no cambian nada.", ""]
    for d in divisas:
        L += _seccion_divisa(d, res_d[d], meta_d[d], largo_d[d], raiz / SALIDA / d, salida, reps_mcs)
    L += ["## Reproducir", "", "```", "PYTHONPATH=src python -m laboratorio.backtest multidivisa --verificar",
          "```", "", "La corrida no se repite: `runs/prueba_multidivisa/HECHO.json` lo impide mientras "
          "exista y guarda el SHA-256 de cada archivo de resultados; `INICIADA.json` guarda cuándo se "
          "abrió y cada reanudación.", "", AVISO, ""]
    salida.parent.mkdir(parents=True, exist_ok=True)
    salida.write_bytes("\n".join(L).encode("utf-8"))
    return salida
