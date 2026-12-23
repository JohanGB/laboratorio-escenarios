"""M4: semáforo de evidencia. Ninguna casilla sin respaldo produce un pronóstico central."""
from __future__ import annotations

import json
import math
import shutil
from pathlib import Path

import pytest

from laboratorio.motor import evidencia as E
from laboratorio.motor import respaldo, respaldo_divisas

RAIZ = Path(__file__).resolve().parents[1]
NIVELES = [0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95, 0.975, 0.99]
COB = {"cobertura": 0.95, "ic_inf": 0.9, "ic_sup": 0.98, "n": 1500, "n_efectivo": 300, "compatible": True}


@pytest.mark.parametrize("conf,cob,estado,texto", [
    ({"exito": True}, COB, E.RESPALDADO, "aprobada"),
    ({"exito": True}, None, E.RESPALDADO, "aprobada"),
    ({"exito": False}, COB, E.DESCRIPTIVO, "no aprobada"),
    (None, COB, E.DESCRIPTIVO, "sin prueba confirmatoria"),
    (None, COB | {"n_efectivo": 29}, E.DESCRIPTIVO, "solo 29 ventanas"),
    (None, COB | {"compatible": False}, E.DESCRIPTIVO, "no es compatible"),
    ({"exito": False}, None, E.SIN_RESPALDO, "no pasó"),
    (None, None, E.SIN_RESPALDO, "no se evaluó"),
])
def test_clasificar(conf, cob, estado, texto):
    obtenido, motivo = E.clasificar(conf, cob)
    assert obtenido == estado and texto in motivo


@pytest.mark.parametrize("estado", [E.DESCRIPTIVO, E.SIN_RESPALDO])
def test_sin_respaldo_no_hay_pronostico_central(estado):
    c = E.Casilla("EUR", 5, estado, "", modelo="m")
    assert set(E.proyectar(c, "m", NIVELES, [0.0] * 11, 4000.0)) == {"p5", "p95"}


def test_el_central_exige_el_modelo_que_paso_la_prueba():
    q = [math.log(x) for x in (0.9, 0.92, 0.95, 0.96, 0.98, 1.01, 1.02, 1.03, 1.05, 1.06, 1.08)]
    c = E.Casilla("EUR", 1, E.RESPALDADO, "", modelo="lightgbm_cuantiles")
    r = E.proyectar(c, "lightgbm_cuantiles", NIVELES, q, 1000.0)
    assert (r["p5"], r["mediana"], r["p95"]) == pytest.approx((950, 1010, 1050))
    assert "mediana" not in E.proyectar(c, "bootstrap_est", NIVELES, q, 1000.0)


def test_estados_reales_coinciden_con_las_conclusiones_publicadas():
    t = E.tabla(RAIZ)
    respaldadas = {k for k, c in t.items() if c.estado == E.RESPALDADO}
    # 16-nov: solo USD a 1 día. 9-dic: 5 de 6 a 1 día (MXN no confirmada).
    assert respaldadas == {(d, 1) for d in ("USD", "EUR", "JPY", "CNY", "CHF", "BRL")}
    assert "no aprobada" in t[("MXN", 1)].motivo and "no aprobada" in t[("USD", 63)].motivo
    assert all(c.estado == E.DESCRIPTIVO for k, c in t.items() if k not in respaldadas)


def test_el_estado_sale_del_respaldo_y_no_esta_escrito_a_mano(tmp_path):
    (tmp_path / "data/respaldo").mkdir(parents=True)
    shutil.copy(RAIZ / respaldo.RUTA, tmp_path / respaldo.RUTA)
    datos = json.loads((RAIZ / respaldo_divisas.RUTA).read_text(encoding="utf-8"))
    datos["confirmatorias"]["EUR"]["1"]["exito"] = False
    del datos["cobertura"]["EUR"]["21"]
    (tmp_path / respaldo_divisas.RUTA).write_text(json.dumps(datos), encoding="utf-8")
    t = E.tabla(tmp_path)
    assert t[("EUR", 1)].estado == E.DESCRIPTIVO and t[("EUR", 21)].estado == E.SIN_RESPALDO


def test_respaldo_divisas_coincide_con_el_reporte_publicado():
    """Las cifras del respaldo son las de reports/prueba_multidivisa.md (redondeo publicado)."""
    datos = json.loads((RAIZ / respaldo_divisas.RUTA).read_text(encoding="utf-8"))
    reporte = (RAIZ / "reports/prueba_multidivisa.md").read_text(encoding="utf-8")
    for d, por_h in datos["confirmatorias"].items():
        fila = next(l for l in reporte.splitlines() if l.startswith(f"| {d} | 0."))
        celdas = [x.strip() for x in fila.strip("|").split("|")]
        assert float(celdas[3]) == pytest.approx(por_h["1"]["relativo"], abs=5e-4)
        assert int(celdas[7]) == por_h["1"]["n"] and ("ÉXITO" in celdas[8]) == por_h["1"]["exito"]


def test_respaldo_divisas_rechaza_un_resultado_alterado(tmp_path):
    carpeta = tmp_path / "runs/prueba_multidivisa"
    carpeta.mkdir(parents=True)
    (carpeta / "x.csv.gz").write_bytes(b"otro")
    (carpeta / "HECHO.json").write_text(json.dumps(
        {"sha256": {"runs/prueba_multidivisa/x.csv.gz": "0" * 64}, "divisas": []}), encoding="utf-8")
    with pytest.raises(ValueError, match="HECHO"):
        respaldo_divisas.generar(tmp_path)
    (carpeta / "x.csv.gz").unlink()
    with pytest.raises(FileNotFoundError, match="reproduccion"):
        respaldo_divisas.generar(tmp_path)


def test_el_reporte_publicado_se_regenera_igual(tmp_path):
    publicado = (RAIZ / E.SALIDA).read_text(encoding="utf-8")
    sello = publicado.split("## Pronósticos del sello del ")[1][:10]
    (tmp_path / "data/respaldo").mkdir(parents=True)
    (tmp_path / "reports").mkdir()
    for r in (respaldo.RUTA, respaldo_divisas.RUTA):
        shutil.copy(RAIZ / r, tmp_path / r)
    nuevo = E.generar(tmp_path, RAIZ / f"pronosticos/{sello}.json").read_text(encoding="utf-8")
    assert nuevo == publicado
    assert E.AVISO in publicado


def test_en_el_reporte_solo_las_respaldadas_muestran_mediana():
    texto = (RAIZ / E.SALIDA).read_text(encoding="utf-8").split("## Pronósticos del sello")[1]
    filas = [l.split("|") for l in texto.splitlines() if l.startswith("| ") and "/" not in l and "`#" in l and l.count("|") == 8]
    assert len(filas) == 35                                    # 7 divisas × 5 horizontes sellados
    for f in filas:
        assert ("Respaldado" in f[4]) == ("no se muestra" not in f[5])
