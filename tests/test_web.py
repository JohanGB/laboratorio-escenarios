"""M6: la página solo recibe lo que la evidencia permite mostrar."""
from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

from laboratorio.motor.evidencia import AVISO, RESPALDADO
from laboratorio.web import generar as g

RAIZ = Path(__file__).resolve().parents[1]
DATOS = json.loads((RAIZ / "web/datos.json").read_text(encoding="utf-8"))
HTML = (RAIZ / "web/index.html").read_text(encoding="utf-8")


def _casi_igual(a, b, ruta="datos"):
    assert type(a) is type(b) or {type(a), type(b)} == {int, float}, ruta
    if isinstance(a, dict):
        assert a.keys() == b.keys(), ruta
        for k in a:
            _casi_igual(a[k], b[k], f"{ruta}.{k}")
    elif isinstance(a, list):
        assert len(a) == len(b), ruta
        for i, (x, y) in enumerate(zip(a, b)):
            _casi_igual(x, y, f"{ruta}[{i}]")
    elif isinstance(a, (int, float)):
        assert a == pytest.approx(b, rel=1e-5, abs=1e-9), ruta
    else:
        assert a == b, ruta


def test_la_mediana_viaja_solo_en_las_casillas_respaldadas():
    vistas = 0
    for d, r in DATOS["rango"].items():
        for h, q in r["horizontes"].items():
            respaldada = DATOS["evidencia"][d][h]["estado"] == RESPALDADO
            assert ("mediana" in q) == respaldada, (d, h)
            assert q["p2_5"] < q["p25"] < q["p75"] < q["p97_5"]
            vistas += respaldada
    assert vistas == 6


def test_datos_publicados_se_regeneran(monkeypatch):
    """Con los datos versionados y el sello que cita. La historia (datos al día, fuera de git) se conserva."""
    monkeypatch.setattr(g, "AL_DIA", Path("no/existe.csv"))
    sello = RAIZ / "pronosticos" / f"{DATOS['sello']}.json"
    monkeypatch.setattr(g.ev, "ultimo_sello", lambda raiz: sello)
    _casi_igual(json.loads(json.dumps(g.construir(RAIZ, DATOS))), DATOS)


def test_la_pagina_es_la_plantilla_con_esos_datos():
    assert HTML == g.pagina(DATOS)
    assert AVISO in HTML


def test_no_salen_trayectorias():
    assert (RAIZ / "web/datos.json").stat().st_size < 150_000
    assert all(len(v) == 1001 and v == sorted(v) for v in DATOS["pagos"]["cuotas"].values())


def test_la_rejilla_reproduce_las_probabilidades_de_la_ficha():
    import numpy as np
    P = DATOS["pagos"]
    r = json.loads((RAIZ / "runs" / P["corrida"] / "resultado.json").read_text(encoding="utf-8"))
    for m, q in P["cuotas"].items():
        for x in P["mezclas"]:
            u = (r["presupuesto"] - x / 100 * r["costo_hoy"]) / (1 - x / 100) / 1e3
            p = 100 * (1 - np.interp(u, q, np.linspace(0, 1, 1001)))
            assert p == pytest.approx(r[f"{m}.hoy{x}.prob_superar"], abs=0.1), (m, x)


def test_autocontenida_y_sin_recomendaciones():
    assert not re.search(r'<script[^>]+src=|<link[^>]+stylesheet|@import|src="http', HTML)
    assert re.findall(r"fetch\(\"([^\"]+)", HTML) == [g.DATOS_EN_LINEA]
    texto = re.sub(r'<style>.*?</style>', "", HTML, flags=re.S).lower()
    for prohibida in ("recomend", "la mejor", "mejor opción", "conviene", "deberías"):
        assert prohibida not in texto


def test_los_enlaces_apuntan_a_archivos_que_existen():
    for e in [*DATOS["enlaces"], {"url": DATOS["enlace_sello"]}]:
        assert (RAIZ / e["url"].removeprefix(g.REPO)).exists(), e["url"]


def test_sin_historia_ni_publicada_falla_claro(tmp_path):
    with pytest.raises(FileNotFoundError, match="historia"):
        g._historia(tmp_path, {}, None)
