"""M5: canasta de pagos en varias divisas. Compara estrategias; no recomienda ninguna."""
from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from laboratorio.motor.casos import pagos_multidivisa as P
from laboratorio.motor.conjunto import vistas_divisas
from laboratorio.motor.ficha import cargar, normalizar
from laboratorio.motor.supuestos import Registro

RAIZ = Path(__file__).resolve().parents[1]


def _vistas(f_eur=lambda t: np.ones(len(t)), f_trm=lambda t: np.ones(len(t)), n=1500):
    fechas = pd.bdate_range("2010-01-01", periods=n)
    t = np.arange(n)
    trm, eur = 4000.0 * f_trm(t), 1.1 * f_eur(t)
    df = pd.concat([pd.DataFrame({"fecha": fechas, "divisa": d, "cop_por_unidad": v, "regimen": "flotacion"})
                    for d, v in (("USD", trm), ("EUR", trm * eur))])
    return vistas_divisas(df)


# --- costos -----------------------------------------------------------------------------------
def test_costo_en_cuotas_a_mano():
    # dos divisas, dos cuotas, un escenario: 100 USD a 4.000 y 10 EUR a 5.000
    razones = np.array([[[1.10, 0.90], [1.20, 1.00]]])            # (escenarios, cuotas, divisas)
    c = P.costo_cuotas(np.array([100.0, 10.0]), np.array([4000.0, 5000.0]), razones)
    assert c == pytest.approx([50 * 4400 + 50 * 4800 + 5 * 4500 + 5 * 5000])


def test_mezcla_es_lineal_y_sus_extremos_son_los_puros():
    cuotas = np.array([90.0, 120.0])
    assert P.mezclar(100.0, cuotas, 1.0) == pytest.approx([100.0, 100.0])
    assert P.mezclar(100.0, cuotas, 0.0) == pytest.approx(cuotas)
    assert P.mezclar(100.0, cuotas, 0.25) == pytest.approx([92.5, 115.0])


def test_forward_con_prima_cero_cuesta_lo_mismo_que_hoy():
    m, n0 = np.array([4000.0, 3000.0]), np.array([3800.0, 3300.0])
    assert P.costo_forward(m, n0, np.array([0.0, 0.0]), 6) == pytest.approx(float(m @ n0))
    assert P.costo_forward(m, n0, np.array([21.0, 0.0]), 6) == pytest.approx(4000 * 3800 * 1.1 + 3000 * 3300)


def test_mercado_quieto_todas_las_variantes_dan_el_costo_de_hoy():
    e = P.escenarios(_vistas(), {"USD": 100.0, "EUR": 50.0}, 6, sims=200, semilla=1)
    for v in P.VARIANTES:
        assert e.cuotas[v] == pytest.approx(np.full(len(e.cuotas[v]), e.costo_hoy))


def test_las_ventanas_usan_la_misma_fecha_para_todas_las_divisas():
    # EUR/USD sube justo lo que baja la TRM: EUR/COP es constante y solo cambia la parte en USD
    v = _vistas(f_eur=lambda t: np.exp(0.0005 * t), f_trm=lambda t: np.exp(-0.0005 * t))
    e = P.escenarios(v, {"EUR": 50.0}, 6, sims=200, semilla=1)
    assert e.cuotas["ventanas"] == pytest.approx(np.full(len(e.cuotas["ventanas"]), e.costo_hoy))
    assert e.cuotas["motor"] == pytest.approx(np.full(200, e.costo_hoy))


def test_sin_fuga_y_reproducible():
    rng = np.random.default_rng(3)
    ruido = np.exp(np.cumsum(rng.normal(0, 0.008, 1500)))
    v = _vistas(f_trm=lambda t: ruido)
    a = P.escenarios(v, {"USD": 1.0}, 3, sims=300, semilla=7)
    b = P.escenarios(v, {"USD": 1.0}, 3, sims=300, semilla=7)
    c = P.escenarios(v, {"USD": 1.0}, 3, sims=300, semilla=8)
    assert all(np.array_equal(a.cuotas[k], b.cuotas[k]) for k in P.VARIANTES)
    assert not np.array_equal(a.cuotas["motor"], c.cuotas["motor"])


# --- tolerancia ----------------------------------------------------------------------------------
@pytest.mark.parametrize("probs,texto", [
    ((5.0, 9.9, 10.0), "cumple con los tres métodos"), ((11.0, 30.0, 12.0), "no cumple con ninguno"),
    ((5.0, 12.0, 30.0), "depende del método (cumple con 1 de 3)"), ((0.0,), "cumple"), ((100.0,), "no cumple")])
def test_veredicto(probs, texto):
    assert P.veredicto(probs, 10.0) == texto


# --- caso con los datos reales --------------------------------------------------------------------
@pytest.fixture(scope="module")
def caso_real():
    d = P.DatosDivisas(RAIZ / "data/processed", RAIZ / "data/raw")
    c = Registro(RAIZ / "data/supuestos/registro.jsonl").conjunto_vigente(P.ids_del_caso())
    return P.calcular(d, c, 2000, 20240501, P.cargar_respaldo(RAIZ))


def test_cifras_reales_coherentes(caso_real):
    r, K = caso_real
    assert r["costo_hoy"] == pytest.approx(sum(r[f"monto.{d}"] * r[f"nivel.{d}"] for d in ("EUR", "CNY", "USD")))
    for v in P.VARIANTES:
        # a más compra hoy, menos dispersión
        p95 = [r[f"{v}.hoy{x}.p95"] for x in (0, 25, 50, 75)]
        assert p95 == sorted(p95, reverse=True)
        assert all(0 <= r[f"{v}.hoy{x}.prob_superar"] <= 100 for x in (0, 25, 50, 75))
    assert r["forward.costo"] > r["costo_hoy"]
    assert all(c.hash for c in K.values())


def test_las_divisas_salen_del_registro_y_no_de_una_lista(caso_real):
    r, _ = caso_real
    assert sorted(k.split(".")[1] for k in r if k.startswith("monto.")) == ["CNY", "EUR", "USD"]


def test_reporte_no_recomienda_y_trae_avisos():
    t = (RAIZ / "reports/pagos_multidivisa.md").read_text(encoding="utf-8")
    bajo = t.lower()
    for prohibida in ("recomend", "la mejor", "mejor opción", "conviene", "deberías", "compre "):
        assert prohibida not in bajo, prohibida
    assert P.AVISO in t and "ILUSTRATIVO" in t and "sin respaldo fuera de muestra" in t
    tabla = t.split("## Tu tolerancia")[1].split("\n## ")[0]
    assert tabla.count("| Mixto") == 3 and "plazo" in tabla


def test_ficha_publicada_se_reproduce_en_main():
    """No regresión: la ficha vigente da su resultado.json campo por campo, con tolerancia 0."""
    rutas = [p for p in RAIZ.glob("runs/*/ficha.json") if json.loads(p.read_text(encoding="utf-8"))["caso"] == P.CASO]
    assert rutas
    f = cargar(max(rutas, key=lambda p: json.loads(p.read_text(encoding="utf-8"))["creada_en"]))
    d = P.DatosDivisas(RAIZ / "data/processed", RAIZ / "data/raw")
    c = Registro(RAIZ / "data/supuestos/registro.jsonl").conjunto(f.pins_supuestos)
    r, _ = P.calcular(d, c, f.parametros["trayectorias"], f.semilla, P.cargar_respaldo(RAIZ))
    guardado = json.loads((RAIZ / "runs" / f.run_id / "resultado.json").read_text(encoding="utf-8"))
    nuevo = json.loads(json.dumps(normalizar(r)))
    assert {k: (nuevo.get(k), guardado.get(k)) for k in set(nuevo) | set(guardado)
            if nuevo.get(k) != guardado.get(k)} == {}


def test_sembrar_no_pisa_ediciones(tmp_path):
    reg = Registro(tmp_path / "r.jsonl")
    assert all(nuevo for _, nuevo in P.sembrar(reg, "x"))
    reg.agregar("pagos.presupuesto_margen_pct", 8, "%", "prueba", "prueba", "x")
    assert not any(nuevo for _, nuevo in P.sembrar(reg, "x"))
    assert reg.vigente("pagos.presupuesto_margen_pct").valor == 8
