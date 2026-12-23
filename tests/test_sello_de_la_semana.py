"""herramientas/sello_de_la_semana.py: cuándo debe existir el sello de la semana."""
import importlib.util
from datetime import date, timedelta
from pathlib import Path

from laboratorio.pronostico import sellos as S

RAIZ = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("sello_de_la_semana", RAIZ / "herramientas/sello_de_la_semana.py")
W = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(W)


def test_festivos_y_primer_dia_habil_coinciden_con_el_laboratorio():
    assert W.festivos() == S.FESTIVOS
    for i in range(730):
        d = date(2026, 12, 14) + timedelta(days=i)
        if S.es_primer_dia_habil(d):
            assert W.se_debe(d, S.FESTIVOS) and not (d.weekday() and W.se_debe(d - timedelta(days=1), S.FESTIVOS))


def test_existe_mira_la_semana_iso(tmp_path):
    (tmp_path / "pronosticos").mkdir()
    (tmp_path / "pronosticos/2026-12-21.json").write_text("{}")
    assert W.existe(date(2026, 12, 27), tmp_path) and not W.existe(date(2026, 12, 28), tmp_path)
