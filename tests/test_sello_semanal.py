"""herramientas/sello_semanal.py con archivos sintéticos: sin internet, sin sellar de verdad."""
import importlib.util
import subprocess
from datetime import date
from pathlib import Path
from types import SimpleNamespace

import pytest

from laboratorio.pronostico import sellos as S

RAIZ = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("sello_semanal", RAIZ / "herramientas" / "sello_semanal.py")
W = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(W)

HOY = date(2026, 12, 14)
PORTADA = ("<script>Tasa</script><h3>Tasa de interés de política</h3><span>Próxima decisión</span>"
           "<span>{prox}</span><div>{tasa}%</div><div>Vigente desde 03/11/2026</div>")
FRED = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=DEXUSEU"
TRM = "https://www.datos.gov.co/api/views/32sa-8pi3/rows.csv?accessType=DOWNLOAD"
CSV_FRED = b"observation_date,DEXUSEU\r\n2026-12-11,1.1\r\n"     # CRLF: los bytes no deben cambiar
TRM_API = W.REEMPLAZOS[TRM]
CSV_API = (b'"valor","unidad","vigenciadesde","vigenciahasta"\n'
           b'"3500","COP","2026-12-15T00:00:00.000","2026-12-15T00:00:00.000"\n')
CSV_TRM = b"VALOR,UNIDAD,VIGENCIADESDE,VIGENCIAHASTA\n3500.00,COP,15/12/2026,15/12/2026\n"


def _foto(carpeta: Path) -> dict:
    return {p.relative_to(carpeta).as_posix(): p.read_bytes() for p in carpeta.rglob("*") if p.is_file()}


class Mundo:
    """Raíz sintética, red falsa y módulos del laboratorio falsos (apunta lo que se le pide)."""

    def __init__(self, raiz: Path):
        self.raiz, self.ordenes = raiz, []
        self.red = {FRED: CSV_FRED, TRM_API: CSV_API,
                    W.URL_BANREP: PORTADA.format(prox="18/12/2026", tasa="12,25").encode()}
        self.politica = "12.25"
        self.sello = SimpleNamespace(returncode=0, stdout="pronosticos/2026-12-14.json\n", stderr="")
        self.al_dia = raiz / "data/al_dia/raw"
        raw = raiz / "data/raw"
        raw.mkdir(parents=True)
        (raw / "MANIFEST.csv").write_text(
            "archivo,url\n"
            f"eur_fred_dexuseu_20261117.csv,{FRED}\ntrm_superfinanciera_20261114.csv,{TRM}\n"
            "banrep_suameca_consolidado_20261114.xlsx,https://suameca.banrep.gov.co/x\n", encoding="utf-8")
        for n in ("eur_fred_dexuseu_20261117.csv", "trm_superfinanciera_20261114.csv",
                  "banrep_suameca_consolidado_20261114.xlsx", "trm_banrep_20261114.xlsx",
                  "ipc_dane_indices_oct2026_20261114.xlsx"):
            (raw / n).write_bytes(b"crudo\n")

    def bajar(self, url):
        if isinstance(self.red[url], Exception):
            raise self.red[url]
        return self.red[url]

    def correr(self, raiz, modulo, *args):
        self.ordenes.append((modulo, *args))
        if modulo == "laboratorio.pronostico":
            return self.sello
        proc = raiz / "data/al_dia/processed"
        proc.mkdir(parents=True, exist_ok=True)
        (proc / "divisas.csv").write_text("fecha,divisa,cop_por_unidad\n2026-12-15,USD,3500\n")
        (proc / "externas_diario.csv").write_text("fecha,brent_usd,dolar_amplio,fed_funds\n2026-12-11,60,,4\n")
        (proc / "tasas_diarias.csv").write_text(f"fecha,politica\n2026-11-13,9\n2026-11-14,{self.politica}\n2026-11-15,\n")
        return SimpleNamespace(returncode=0, stdout="", stderr="")

    def ejecutar(self, **k):
        return W.ejecutar(self.raiz, k.pop("hoy", HOY), bajar=self.bajar, correr=self.correr, **k)

    @property
    def sellos(self):
        return [o for o in self.ordenes if o[0] == "laboratorio.pronostico"]

    @property
    def log(self):
        return (self.raiz / "data/al_dia/sello.log").read_text(encoding="utf-8")


@pytest.fixture
def mundo(tmp_path, monkeypatch):
    monkeypatch.setattr(W, "subir", lambda raiz, nuevo, log: log(f"subir {nuevo}"))
    return Mundo(tmp_path)


def test_fuentes_salen_del_manifiesto_real():
    f = W.fuentes(RAIZ)
    assert len(f) == 10 and f["trm_superfinanciera"] == TRM and f["eur_fred_dexuseu"] == FRED
    assert {u.rsplit("=", 1)[1] for u in f.values()} - {"DOWNLOAD"} == {
        "DEXUSEU", "DEXMXUS", "DEXJPUS", "DEXCHUS", "DEXSZUS", "DEXBZUS", "DCOILBRENTEU", "DTWEXBGS", "DFF"}


def test_trm_de_la_api_queda_con_el_formato_original():
    api = (b'"valor","unidad","vigenciadesde","vigenciahasta"\n'
           b'"3502.5","COP","2026-12-12T00:00:00.000","2026-12-14T00:00:00.000"\n'
           b'"3505.18","COP","2026-12-16T00:00:00.000","2026-12-16T00:00:00.000"\n')
    assert W.trm_formato_original(api) == (b"VALOR,UNIDAD,VIGENCIADESDE,VIGENCIAHASTA\n"
        b"3505.18,COP,16/12/2026,16/12/2026\n3502.50,COP,12/12/2026,14/12/2026\n")
    with pytest.raises(ValueError):
        W.trm_formato_original(b"<html>error</html>")


def test_nombres_bytes_y_borrado_de_semanas_anteriores_sin_tocar_raw(mundo):
    mundo.al_dia.mkdir(parents=True)
    (mundo.al_dia / "eur_fred_dexuseu_20261207.csv").write_bytes(b"viejo")
    antes = _foto(mundo.raiz / "data/raw")
    assert mundo.ejecutar() == 0
    hay = _foto(mundo.al_dia)
    assert set(hay) == {"eur_fred_dexuseu_20261214.csv", "trm_superfinanciera_20261214.csv",
                        "banrep_suameca_consolidado_20261114.xlsx", "trm_banrep_20261114.xlsx",
                        "ipc_dane_indices_oct2026_20261114.xlsx"}
    assert hay["eur_fred_dexuseu_20261214.csv"] == CSV_FRED
    assert _foto(mundo.raiz / "data/raw") == antes


def test_sella_con_notas_y_sin_motivo_fuera_de_dia(mundo):
    assert mundo.ejecutar() == 0
    (orden,) = mundo.sellos
    assert orden[:3] == ("laboratorio.pronostico", "sellar", "--notas-datos") and len(orden) == 4
    assert W.hashlib.sha256(CSV_FRED).hexdigest() in orden[3] and "12.25 %" in orden[3]
    assert "subir True" in mundo.log


def test_en_seco_no_sella_ni_sube(mundo):
    assert mundo.ejecutar(en_seco=True) == 0
    assert mundo.sellos == [] and "subir" not in mundo.log and "USD/COP: último dato 2026-12-15" in mundo.log


@pytest.mark.parametrize("sello_previo, hoy", [("2026-12-15", date(2026, 12, 15)),    # ya existe
                                               ("2026-12-14", date(2026, 12, 15)),    # ya hay esta semana
                                               (None, date(2026, 12, 15))])           # no es el primer día
def test_mensajes_reales_de_no_toca_son_exito(mundo, sello_previo, hoy):
    """Los textos se toman de sellos.sellar: si cambian allí, esta prueba falla."""
    if sello_previo:
        (mundo.raiz / "pronosticos").mkdir()
        (mundo.raiz / f"pronosticos/{sello_previo}.json").write_text("{}")
    with pytest.raises(RuntimeError) as e:
        S.sellar(mundo.raiz, hoy=hoy, vistas={})
    mundo.sello = SimpleNamespace(returncode=1, stdout="", stderr=f"Traceback...\nRuntimeError: {e.value}\n")
    assert mundo.ejecutar(hoy=hoy) == 0
    assert "hoy no toca sellar" in mundo.log and "subir False" in mundo.log


def test_otro_error_del_sello_no_es_exito(mundo):
    mundo.sello = SimpleNamespace(returncode=1, stdout="", stderr="RuntimeError: cuantiles no monótonos\n")
    assert mundo.ejecutar() == 1
    assert "cuantiles no monótonos" in mundo.log


@pytest.mark.parametrize("malo", [OSError("sin red"), b"<!DOCTYPE html>\n", b"observation_date,DEXUSEU"])
def test_descarga_mala_no_sella_ni_borra_lo_anterior(mundo, malo):
    mundo.al_dia.mkdir(parents=True)
    (mundo.al_dia / "eur_fred_dexuseu_20261207.csv").write_bytes(b"viejo")
    mundo.red[FRED] = malo
    assert mundo.ejecutar() == 1
    assert list(_foto(mundo.al_dia)) == ["eur_fred_dexuseu_20261207.csv"] and mundo.ordenes == []


def test_manual_mas_reciente_gana_y_el_anterior_se_aparta(mundo):
    mundo.al_dia.mkdir(parents=True)
    for f in ("20261201", "20261213"):
        (mundo.al_dia / f"banrep_suameca_consolidado_{f}.xlsx").write_bytes(f.encode())
    assert mundo.ejecutar() == 0
    assert [p.name for p in mundo.al_dia.glob("banrep_*")] == ["banrep_suameca_consolidado_20261213.xlsx"]
    assert (mundo.raiz / "data/al_dia/anteriores/banrep_suameca_consolidado_20261201.xlsx").exists()


def test_tasa_distinta_no_sella_y_pide_reexportar(mundo):
    mundo.red[W.URL_BANREP] = PORTADA.format(prox="29/01/2027", tasa="12,50").encode()
    assert mundo.ejecutar(hoy=date(2026, 12, 21)) == 1
    assert mundo.sellos == [] and "reexportar SUAMECA" in mundo.log


def test_portada_bloqueada_usa_la_ultima_lectura_hasta_la_siguiente_decision(mundo):
    assert mundo.ejecutar(en_seco=True) == 0                         # guarda la lectura (decisión: 18-dic)
    mundo.red[W.URL_BANREP] = b"<title>Radware Block Page</title>"
    assert mundo.ejecutar(hoy=date(2026, 12, 15)) == 0 and len(mundo.sellos) == 1
    assert mundo.ejecutar(hoy=date(2026, 12, 21)) == 1 and len(mundo.sellos) == 1
    assert "--confirmar-politica" in mundo.log


def test_portada_sin_actualizar_tras_la_decision_no_sirve(mundo):
    assert mundo.ejecutar(hoy=date(2026, 12, 21)) == 1 and mundo.sellos == []


def test_subir_empuja_la_rama_y_reintenta_un_sello_pendiente(tmp_path):
    raiz, remoto = tmp_path / "repo", tmp_path / "remoto.git"

    def git(*a):
        return subprocess.run(["git", "-c", "user.name=p", "-c", "user.email=p@example.invalid",
                               "-c", "commit.gpgsign=false", *a], check=True, capture_output=True, text=True).stdout

    def sello(n):
        (raiz / "pronosticos").mkdir(exist_ok=True)
        (raiz / f"pronosticos/{n}.json").write_text("{}")
        git("-C", str(raiz), "add", ".")
        git("-C", str(raiz), "commit", "-qm", n)
    git("init", "-q", "--bare", str(remoto))
    git("init", "-q", "-b", "rama", str(raiz))
    git("-C", str(raiz), "remote", "add", "origin", str(remoto))
    dichos = []
    sello("a")
    W.subir(raiz, True, dichos.append)
    W.subir(raiz, False, dichos.append)                              # nada pendiente: no dice nada
    assert dichos == ["e) rama rama subida"]
    sello("b")
    W.subir(raiz, False, dichos.append)
    assert git("-C", str(remoto), "rev-parse", "rama") == git("-C", str(raiz), "rev-parse", "HEAD")
    git("-C", str(raiz), "remote", "set-url", "origin", str(tmp_path / "no-existe"))
    with pytest.raises(W.Fallo, match="git push falló"):
        W.subir(raiz, True, dichos.append)


def test_mensaje_con_tildes_llega_bien_desde_el_proceso_hijo(tmp_path):
    (tmp_path / "src").mkdir()
    (tmp_path / "src/falso_sello.py").write_text(
        "raise RuntimeError('2026-12-15 no es el primer día hábil de su semana')\n", encoding="utf-8")
    dichos = []
    assert W.sellar(tmp_path, "notas", lambda raiz, *a: W.correr_modulo(raiz, "falso_sello"), dichos.append) is False
    assert "primer día hábil" in dichos[0]
