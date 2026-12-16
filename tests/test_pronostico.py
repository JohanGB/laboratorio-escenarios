"""Sección 7 del prerregistro multidivisa: pronósticos sellados (datos sintéticos, salvo la prueba
de inmutabilidad, que recorre el historial de git real de pronosticos/)."""
import json
import subprocess
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from laboratorio.backtest.datos import Vista
from laboratorio.pronostico import sellos as S

RAIZ = Path(__file__).resolve().parents[1]
_GIT = ["git", "-c", "user.name=prueba", "-c", "user.email=prueba@example.invalid", "-c", "commit.gpgsign=false"]


def _vista(n: int, semilla: int) -> Vista:
    rng = np.random.default_rng(semilla)
    f = pd.bdate_range("2015-01-02", periods=n)
    logp = np.log(3000) + np.cumsum(rng.normal(0, 0.006, n))
    r = np.concatenate([[np.nan], np.diff(logp)])
    ext = pd.DataFrame({"brent_usd": 60 + rng.normal(0, 1, n).cumsum() * 0.1, "dolar_amplio": 110.0,
                        "fed_funds": 1.0, "politica": 4.0}, index=f)
    return Vista(f, logp, r, np.zeros(n, bool), np.full(n, "", object), ext)


@pytest.fixture
def repo(tmp_path, monkeypatch):
    subprocess.run([*_GIT, "init", "-q", str(tmp_path)], check=True)
    subprocess.run([*_GIT, "-C", str(tmp_path), "commit", "-q", "--allow-empty", "-m", "x"], check=True)
    monkeypatch.setattr(S, "DIVISAS", ("USD", "EUR"))
    monkeypatch.setattr(S, "_git", lambda raiz, *a: subprocess.run([*_GIT, "-C", str(raiz), *a],
                                                                   capture_output=True, text=True))
    return tmp_path


@pytest.fixture(scope="module")
def vistas():
    return {"USD": _vista(1400, 1), "EUR": _vista(1400, 2)}


def test_primer_dia_habil_con_festivos():
    assert S.es_primer_dia_habil(date(2026, 12, 14))            # lunes
    assert not S.es_primer_dia_habil(date(2026, 12, 15))        # martes
    assert S.es_primer_dia_habil(date(2026, 11, 17))            # lunes 16 festivo
    assert not S.es_primer_dia_habil(date(2026, 12, 19))        # sábado


def test_modelos_sellados_son_los_del_prerregistro():
    assert S.SELLADOS == {1: "lightgbm_cuantiles", 5: "bootstrap_est_filtrado",
                          21: "bootstrap_est_filtrado", 63: "bootstrap_est_filtrado",
                          252: "bootstrap_est_filtrado"}
    assert S.REFERENCIA == "sim_hist_pond" and S.MIN_SELLOS_PRUEBA == 40
    assert S.DIVISAS == ("USD", "EUR", "MXN", "JPY", "CNY", "CHF", "BRL")


def test_fuera_de_dia_exige_motivo(repo, vistas):
    with pytest.raises(RuntimeError, match="primer día hábil"):
        S.sellar(repo, hoy=date(2026, 12, 15), vistas=vistas)


def test_sello_completo_con_commit_y_sin_repetir_semana(repo, vistas):
    p = S.sellar(repo, hoy=date(2026, 12, 15), motivo_fuera_de_dia="primer sello", vistas=vistas)
    s = json.loads(p.read_text(encoding="utf-8"))
    assert s["fecha_sello"] == "2026-12-15" and s["primer_dia_habil"] is False
    assert s["motivo_fuera_de_dia"] == "primer sello" and "No es asesoría" in s["aviso"]
    for d in ("USD", "EUR"):
        info = s["divisas"][d]
        assert info["origen"] == str(vistas[d].fechas[-1].date())
        assert set(info["horizontes"]) == {"1", "5", "21", "63", "252"}
        for h, x in info["horizontes"].items():
            assert x["modelo"] == S.SELLADOS[int(h)] and x["referencia"] == "sim_hist_pond"
            for clave in ("q", "q_referencia"):
                q = np.array(x[clave])
                assert len(q) == 11 and np.all(np.diff(q) >= 0)
    log = subprocess.run([*_GIT, "-C", str(repo), "log", "--format=%s", "--", "pronosticos/"],
                         capture_output=True, encoding="utf-8").stdout
    assert "Sello de pronósticos 2026-12-15" in log
    with pytest.raises(RuntimeError, match="ya existe"):
        S.sellar(repo, hoy=date(2026, 12, 15), motivo_fuera_de_dia="x", vistas=vistas)
    with pytest.raises(RuntimeError, match="semana"):
        S.sellar(repo, hoy=date(2026, 12, 17), motivo_fuera_de_dia="x", vistas=vistas)


def test_puntua_solo_horizontes_vencidos(repo, vistas):
    corto = {d: _recortar(v, v.n - 30) for d, v in vistas.items()}
    S.sellar(repo, hoy=date(2026, 12, 14), vistas=corto)
    pt = S.puntuar(S.leer_sellos(repo), vistas)
    assert set(pt["h"]) == {1, 5, 21}                     # 30 datos después: 63 y 252 no vencen
    v, o = vistas["USD"], corto["USD"].n - 1
    y5 = pt.query("divisa == 'USD' and h == 5")["y"].iloc[0]
    assert np.isclose(y5, v.logp[o + 5] - v.logp[o])
    rep = S.evaluar(repo, vistas=vistas).read_text(encoding="utf-8")
    assert "Sellos: 1" in rep and "—" in rep and "No es asesoría" in rep


def _recortar(v: Vista, k: int) -> Vista:
    return v.hasta(k - 1)


def test_ningun_sello_se_edito_despues_de_su_primer_commit():
    """Prerregistro multidivisa, sección 7: los sellos no se editan nunca."""
    r = subprocess.run(["git", "-C", str(RAIZ), "log", "--format=%H", "--diff-filter=MDRT", "--",
                        "pronosticos/"], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert r.stdout.strip() == "", f"commits que modificaron o borraron sellos: {r.stdout.split()}"
