"""M3: candado y corrida única de la evaluación multidivisa, probados SOLO con datos sintéticos.

Ninguna prueba llama a `cargar_prueba_divisa`, `cargar_niveles_canasta` ni `correr_multidivisa`
sobre la raíz real del proyecto: los datos reales de las divisas nuevas desde 2020 no se abren aquí.
"""
import contextlib
import io
import json
import subprocess
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from laboratorio.backtest import final, final_divisas as fd
from laboratorio.backtest.datos_divisas import cargar_desarrollo_divisa
from laboratorio.backtest.particion import HORIZONTES, HORIZONTES_LARGOS, INICIO_PRUEBA_FINAL
from laboratorio.modelos.bootstrap import BootstrapEstacionario
from laboratorio.modelos.lineas_base import EWMA, CaminataAleatoria, SimulacionHistorica

# Catálogo barato con los nombres fijados (el candidato y la base deben existir).
CAT = {"caminata_aleatoria": (lambda: CaminataAleatoria(), 21),
       "sim_hist_pond": (lambda: SimulacionHistorica(ventana=None, lam=0.994), 21),
       "lightgbm_cuantiles": (lambda: EWMA(0.94), 21)}
_L = HORIZONTES_LARGOS
CAT_L = {"caminata_aleatoria": (lambda: CaminataAleatoria(horizontes=_L), 21)}
VARIANTES = (("filtrada", "bootstrap_est_filtrado", "trm"), ("sin filtrar", "bootstrap_est", "trm"))
DIVISAS = ("EUR", "MXN")
SRC = "src"
_GIT = ["git", "-c", "user.name=prueba", "-c", "user.email=prueba@example.invalid",
        "-c", "commit.gpgsign=false", "-c", "tag.gpgsign=false", "-c", "core.autocrlf=false"]


def _git(raiz: Path, *args: str) -> str:
    return subprocess.run([*_GIT, "-C", str(raiz), *args], check=True, capture_output=True,
                          text=True).stdout.strip()


def _sellar(raiz: Path) -> None:
    if not (raiz / ".git").exists():
        _git(raiz, "init", "-q")
    _git(raiz, "add", "-A")
    _git(raiz, "commit", "-q", "--allow-empty", "-m", "M3: prerregistro multidivisa")
    _git(raiz, "tag", "-f", fd.ETIQUETA)


def _raiz(tmp: Path, sellar: bool = True) -> Path:
    rng = np.random.default_rng(11)
    idx = pd.bdate_range("2014-01-02", "2022-12-30")
    n = len(idx)
    est = np.where((idx >= "2020-02-20") & (idx <= "2020-06-30"), "covid_2020", "")
    proc = tmp / "data" / "processed"
    proc.mkdir(parents=True)
    trm = 3000 * np.exp(np.cumsum(rng.normal(0, 0.006, n)))
    pd.DataFrame({"fecha": idx, "trm": trm, "regimen": "flotacion", "estres": est}).to_csv(
        proc / "trm.csv", index=False)
    filas = [pd.DataFrame({"fecha": idx, "divisa": "USD", "cop_por_unidad": trm, "regimen": "flotacion"})]
    for d, s in (("EUR", 1.1), ("MXN", 0.05)):
        usd_x = s * np.exp(np.cumsum(rng.normal(0, 0.005, n)))
        filas.append(pd.DataFrame({"fecha": idx, "divisa": d, "cop_por_unidad": trm * usd_x,
                                   "regimen": "flotacion"}))
    df = pd.concat(filas)
    df["ret_log"] = np.nan
    df[["fecha", "divisa", "cop_por_unidad", "ret_log", "regimen"]].to_csv(proc / "divisas.csv", index=False)
    pd.DataFrame({"fecha": idx, "brent_usd": 60.0, "dolar_amplio": 100.0, "fed_funds": 1.0}).to_csv(
        proc / "externas_diario.csv", index=False)
    pd.DataFrame({"fecha": idx, "politica": 4.0}).to_csv(proc / "tasas_diarias.csv", index=False)
    (tmp / "data" / "raw").mkdir()
    (tmp / "data" / "raw" / "crudo.csv").write_bytes(b"fecha,valor\n2014-01-02,1\n")
    (tmp / ".gitignore").write_bytes(b"data/processed/\nruns/\nreports/\n__pycache__/\n")
    (tmp / SRC / "paquete").mkdir(parents=True)
    (tmp / SRC / "paquete" / "a.py").write_bytes(b"x = 1\n")
    (tmp / "docs").mkdir()
    (tmp / fd.PRERREGISTRO).write_text(
        "# Prerregistro multidivisa\n\n" + "\n".join(
            f"- `{k}`: `{v}`" for k, v in fd.hashes_actuales(tmp, tmp / SRC).items()) + "\n",
        encoding="utf-8")
    if sellar:
        _sellar(tmp)
    return tmp


def test_hashes_incluyen_divisas_y_scikit_learn(tmp_path):
    raiz = _raiz(tmp_path, sellar=False)
    h = fd.hashes_actuales(raiz, raiz / SRC)
    assert set(h) == {"hash_codigo", "hash_entorno", "hash_divisas_csv", "hash_trm_csv",
                      "hash_externas_diario_csv", "hash_tasas_diarias_csv"}
    assert "scikit-learn" in final.entorno(fd.PAQUETES)
    assert h["hash_entorno"] != final.hash_entorno()          # el de la prueba final no lo cubre


def test_sin_etiqueta_no_se_lee_nada(tmp_path):
    raiz = _raiz(tmp_path, sellar=False)
    _git(raiz, "init", "-q"); _git(raiz, "add", "-A"); _git(raiz, "commit", "-q", "-m", "x")
    with pytest.raises(RuntimeError, match="prerregistro-multidivisa"):
        fd.cargar_prueba_divisa(raiz, "EUR", raiz / SRC)


def test_la_etiqueta_de_la_prueba_final_no_abre_la_multidivisa(tmp_path):
    raiz = _raiz(tmp_path, sellar=False)
    _git(raiz, "init", "-q"); _git(raiz, "add", "-A"); _git(raiz, "commit", "-q", "-m", "x")
    _git(raiz, "tag", final.ETIQUETA)
    with pytest.raises(RuntimeError):
        fd.cargar_prueba_divisa(raiz, "EUR", raiz / SRC)


def test_un_byte_de_codigo_distinto_impide_leer(tmp_path):
    raiz = _raiz(tmp_path)
    (raiz / SRC / "paquete" / "a.py").write_bytes(b"x = 2\n")
    with pytest.raises(RuntimeError, match="hash_codigo"):
        fd.cargar_prueba_divisa(raiz, "EUR", raiz / SRC)


def test_datos_cambiados_impiden_leer(tmp_path):
    raiz = _raiz(tmp_path)
    p = raiz / "data" / "processed" / "divisas.csv"
    p.write_bytes(p.read_bytes() + b"\n")
    with pytest.raises(RuntimeError, match="hash_divisas_csv"):
        fd.cargar_prueba_divisa(raiz, "EUR", raiz / SRC)


def test_con_todo_en_orden_entrega_la_historia_y_el_desarrollo_sigue_cortado(tmp_path):
    raiz = _raiz(tmp_path)
    vista, primero = fd.cargar_prueba_divisa(raiz, "EUR", raiz / SRC)
    corte = pd.Timestamp(INICIO_PRUEBA_FINAL)
    assert vista.fechas[primero] >= corte > vista.fechas[primero - 1]
    dev = cargar_desarrollo_divisa(raiz, "EUR")
    assert dev.fechas.max() < corte and dev.n == primero
    assert np.array_equal(dev.logp, vista.logp[:primero])


def test_rendimiento_canasta_sin_rebalanceo():
    w = np.array([0.5, 0.5])
    acum = np.log(np.array([[1.10, 0.90]]))
    assert np.isclose(fd.rendimiento_canasta(acum, w)[0], np.log(1.0))
    assert np.isclose(fd.rendimiento_canasta(np.zeros((1, 2)), w)[0], 0.0)


@pytest.fixture(scope="module")
def corrida(tmp_path_factory):
    raiz = _raiz(tmp_path_factory.mktemp("multidivisa"))
    impreso = io.StringIO()
    with contextlib.redirect_stdout(impreso):
        salida = fd.correr_multidivisa(raiz, raiz / SRC, divisas=DIVISAS, catalogo=CAT,
                                       catalogo_largo=CAT_L, variantes=VARIANTES, sims=300,
                                       reps_mcs=50)
    return raiz, salida, impreso.getvalue()


def test_origenes_desde_el_corte_y_embargo(corrida):
    raiz, _, _ = corrida
    for d in DIVISAS:
        vista, primero = fd.cargar_prueba_divisa(raiz, d, raiz / SRC)
        for carpeta, hmax, cat in ((fd.SALIDA, max(HORIZONTES), CAT),
                                   (fd.SALIDA_LARGO, max(HORIZONTES_LARGOS), CAT_L)):
            for m in cat:
                t = pd.read_csv(raiz / carpeta / d / f"{m}.csv.gz", parse_dates=["fecha"])
                assert t["origen"].min() == primero and t["origen"].max() == vista.n - 1 - hmax
                j = json.loads((raiz / carpeta / d / f"{m}.json").read_text(encoding="utf-8"))
                assert j["prueba_multidivisa"] is True and j["divisa"] == d


def test_canasta_solo_usa_datos_hasta_el_origen(corrida):
    raiz, _, _ = corrida
    can = pd.read_csv(raiz / fd.SALIDA / "canasta.csv.gz", parse_dates=["fecha"])
    assert set(can["variante"]) == {v[0] for v in VARIANTES} and set(can["h"]) == {21, 63}
    assert can["fecha"].min() >= pd.Timestamp(INICIO_PRUEBA_FINAL)
    assert (can["q_0.025"] < can["q_0.975"]).all() and can["y"].notna().all()


def test_reporte_tiene_familia_de_seis_formato_y_aviso(corrida):
    raiz, salida, _ = corrida
    texto = salida.read_text(encoding="utf-8")
    assert "parcialmente vista" in texto and "No es asesoría financiera" in texto
    assert "Pruebas confirmatorias" in texto and "canasta" in texto
    for palabra in ("compre", "recomendamos", "la mejor opción"):
        assert palabra not in texto.lower()


def test_no_imprime_cifras_y_no_se_repite(corrida):
    raiz, _, impreso = corrida
    for linea in impreso.splitlines():
        assert linea.endswith(": listo") or linea.endswith(": en caché") or linea == "canasta: lista"
    hecho = json.loads((raiz / fd.SALIDA / "HECHO.json").read_text(encoding="utf-8"))
    assert hecho["divisas"] == list(DIVISAS) and hecho["etiqueta"] == fd.ETIQUETA
    assert any(k.endswith("canasta.csv.gz") for k in hecho["sha256"])
    ini = json.loads((raiz / fd.SALIDA / "INICIADA.json").read_text(encoding="utf-8"))
    assert ini["entorno"] == final.entorno(fd.PAQUETES)
    with pytest.raises(RuntimeError, match="ya se corrió"):
        fd.correr_multidivisa(raiz, raiz / SRC, divisas=DIVISAS, catalogo=CAT, catalogo_largo=CAT_L,
                              variantes=VARIANTES, sims=300, reps_mcs=50)
