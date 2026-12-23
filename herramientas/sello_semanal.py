"""Sello semanal de pronósticos sin intervención (sección 7 de docs/prerregistro_multidivisa.md).

  python herramientas/sello_semanal.py              # descarga, limpia, comprueba la tasa, sella y sube
  python herramientas/sello_semanal.py --en-seco    # lo mismo, pero se detiene antes de sellar
  python herramientas/sello_semanal.py --confirmar-politica 12,25 --vigente-desde 2026-11-03 \
         --proxima-decision 2026-12-18              # lectura a mano de la tasa (no descarga ni sella)

Pasos: (a) descarga a data/al_dia/raw/ las series de FRED y la TRM de Superfinanciera, con las URL
de data/raw/MANIFEST.csv (la de la TRM se cambia por la que la reemplazó: ver REEMPLAZOS); (b) deja allí la copia más reciente de los tres archivos que se exportan a
mano (SUAMECA, TRM del Banco de la República, IPC del DANE); (c) corre la limpieza; compara la tasa
de política con la que publica el Banco de la República; (d) sella; (e) sube la rama actual.
Todo queda en data/al_dia/sello.log.

No toca data/raw/, data/processed/ ni runs/, y nunca edita ni rehace un archivo de pronosticos/.
Termina con 0 si selló o si hoy no tocaba sellar, y con 1 si algo falló o la tasa no se pudo
comprobar (en ese caso no sella: un sello no se puede corregir después).

Tasa de política: se lee una vez la portada de banrep.gov.co, que publica la tasa vigente y la fecha
de la próxima decisión. El sitio suele bloquear a los programas (CAPTCHA); el script no intenta
evadirlo. Si no puede leerla, vale la última lectura guardada en data/al_dia/politica_banrep.json
solo mientras no haya llegado la fecha de la siguiente decisión.

No es asesoría financiera.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import html
import io
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.request
from datetime import date, datetime
from decimal import Decimal
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
AL_DIA = Path("data") / "al_dia"
FUENTES = ("https://fred.stlouisfed.org/", "https://www.datos.gov.co/")   # las que se descargan solas
MANUALES = ("banrep_suameca", "trm_banrep", "ipc_dane")
# datos.gov.co retiró rows.csv el 21-dic-2026 (HTTP 410). El manifiesto no se toca, porque describe la
# descarga original; se baja de la API que la reemplaza y se guarda con el formato de siempre.
REEMPLAZOS = {
    "https://www.datos.gov.co/api/views/32sa-8pi3/rows.csv?accessType=DOWNLOAD":
        "https://www.datos.gov.co/resource/32sa-8pi3.csv?$order=vigenciadesde%20DESC&$limit=50000",
}
URL_BANREP = "https://www.banrep.gov.co/es"
# Mensajes de laboratorio.pronostico.sellos que significan «hoy no toca sellar», no un error.
NO_TOCA = ("ya existe el sello", "ya hay un sello en la semana", "no es el primer día hábil")


class Fallo(RuntimeError):
    """Error esperable, con mensaje para el registro: no se sella."""


class Registro:
    def __init__(self, ruta: Path):
        self.ruta = ruta
        ruta.parent.mkdir(parents=True, exist_ok=True)

    def __call__(self, texto: str) -> None:
        linea = f"{datetime.now().astimezone().isoformat(timespec='seconds')}  {texto}"
        with open(self.ruta, "a", encoding="utf-8", newline="\n") as f:
            f.write(linea + "\n")
        print(linea)


def descargar(url: str) -> bytes:
    with urllib.request.urlopen(url, timeout=120) as r:
        return r.read()


# --- a) descargas ---------------------------------------------------------------

def fuentes(raiz: Path) -> dict[str, str]:
    """{prefijo: url} de las fuentes con descarga directa, según data/raw/MANIFEST.csv."""
    with open(raiz / "data" / "raw" / "MANIFEST.csv", encoding="utf-8", newline="") as f:
        return {re.sub(r"_\d{8}\.csv$", "", r["archivo"]): r["url"]
                for r in csv.DictReader(f) if r["url"].startswith(FUENTES)}


def trm_formato_original(datos: bytes) -> bytes:
    """El CSV de la API de la TRM con el formato de rows.csv: encabezado en mayúsculas, fechas
    DD/MM/AAAA, dos decimales y de la más reciente a la más antigua. No cambia ningún valor."""
    filas = list(csv.DictReader(io.StringIO(datos.decode("utf-8-sig"))))
    if not filas or not {"valor", "unidad", "vigenciadesde", "vigenciahasta"} <= set(filas[0]):
        raise ValueError(f"la respuesta no es la tabla de la TRM: {datos[:60]!r}")

    def fecha(x: str) -> str:
        return datetime.fromisoformat(x).strftime("%d/%m/%Y")

    def valor(x: str) -> str:
        v = Decimal(x)
        return f"{v:.2f}" if v == round(v, 2) else x
    filas.sort(key=lambda r: r["vigenciadesde"], reverse=True)
    lineas = ["VALOR,UNIDAD,VIGENCIADESDE,VIGENCIAHASTA"]
    lineas += [f"{valor(r['valor'])},{r['unidad']},{fecha(r['vigenciadesde'])},{fecha(r['vigenciahasta'])}"
               for r in filas]
    return ("\n".join(lineas) + "\n").encode("utf-8")


def _fechados(carpeta: Path, prefijo: str, extension: str) -> list[tuple[str, Path]]:
    """[(AAAAMMDD, ruta)] de los archivos `<prefijo>[_...]_<AAAAMMDD>.<extension>`, por fecha."""
    if not carpeta.exists():
        return []
    patron = re.compile(rf"{re.escape(prefijo)}(?:_.*)?_(\d{{8}})\.{extension}", re.I)
    return sorted((m.group(1), p) for p in carpeta.iterdir() if (m := patron.fullmatch(p.name)))


def _validar(prefijo: str, url: str, datos: bytes, raiz: Path) -> None:
    """Descarta páginas de error y archivos truncados antes de guardar nada."""
    encabezado = datos.split(b"\n", 1)[0].decode("utf-8", "replace").strip().lower()
    if "fredgraph.csv?id=" in url:
        bien = encabezado == f"observation_date,{url.rsplit('=', 1)[1].lower()}"
    else:
        bien = "vigenciadesde" in encabezado and "valor" in encabezado
    if not bien:
        raise Fallo(f"{prefijo}: la descarga no es el CSV esperado (empieza por {encabezado[:60]!r})")
    previos = _fechados(raiz / "data" / "raw", prefijo, "csv")
    if previos and datos.count(b"\n") < 0.99 * previos[-1][1].read_bytes().count(b"\n"):
        raise Fallo(f"{prefijo}: la descarga trae menos filas que la de data/raw (¿truncada?)")


def descargar_fuentes(raiz: Path, hoy: date, bajar, log) -> dict[str, str]:
    """Descarga todo en memoria; solo si todo está bien escribe y borra las semanas anteriores."""
    datos = {}
    for prefijo, url in fuentes(raiz).items():
        try:
            datos[prefijo] = bajar(REEMPLAZOS.get(url, url))
            if url in REEMPLAZOS:
                original = hashlib.sha256(datos[prefijo]).hexdigest()
                datos[prefijo] = trm_formato_original(datos[prefijo])
                log(f"a) {prefijo}: bajado de {REEMPLAZOS[url]} (SHA-256 de la respuesta {original}) "
                    "y pasado al formato original")
        except Exception as e:
            raise Fallo(f"{prefijo}: no se pudo descargar {REEMPLAZOS.get(url, url)} ({e})") from e
        _validar(prefijo, url, datos[prefijo], raiz)
    carpeta = raiz / AL_DIA / "raw"
    carpeta.mkdir(parents=True, exist_ok=True)
    sha = {}
    for prefijo, contenido in datos.items():
        destino = carpeta / f"{prefijo}_{hoy:%Y%m%d}.csv"
        destino.write_bytes(contenido)
        for _, viejo in _fechados(carpeta, prefijo, "csv"):
            if viejo != destino:
                viejo.unlink()
                log(f"a) borrado {viejo.name}")
        sha[destino.name] = hashlib.sha256(contenido).hexdigest()
        log(f"a) descargado {destino.name} ({len(contenido)} bytes, SHA-256 {sha[destino.name]})")
    return sha


# --- b) archivos que se exportan a mano ------------------------------------------

def copiar_manuales(raiz: Path, log) -> list[str]:
    """Deja en data/al_dia/raw/ solo la copia más reciente de cada archivo manual. Las copias
    anteriores se apartan a data/al_dia/anteriores/ (no se pueden volver a descargar)."""
    carpeta = raiz / AL_DIA / "raw"
    carpeta.mkdir(parents=True, exist_ok=True)
    usados = []
    for prefijo in MANUALES:
        propios = _fechados(carpeta, prefijo, "xlsx")
        sin_fecha = {p for p in carpeta.glob(f"{prefijo}*")} - {p for _, p in propios}
        if sin_fecha:
            raise Fallo(f"{min(sin_fecha).name}: el nombre debe terminar en _AAAAMMDD.xlsx "
                        "(fecha de la descarga)")
        todos = _fechados(raiz / "data" / "raw", prefijo, "xlsx") + propios
        if not todos:
            raise Fallo(f"falta {prefijo}_*.xlsx en data/raw y en data/al_dia/raw")
        ultimo = max(todos, key=lambda t: (t[0], t[1].parent == carpeta))[1]
        destino = carpeta / ultimo.name
        if ultimo != destino:
            shutil.copyfile(ultimo, destino)
        for _, p in propios:
            if p != destino:
                aparte = raiz / AL_DIA / "anteriores"
                aparte.mkdir(exist_ok=True)
                p.replace(aparte / p.name)
                log(f"b) {p.name} apartado a data/al_dia/anteriores/")
        usados.append(destino.name)
        log(f"b) se usa {destino.name}")
    return usados


# --- c) limpieza y fechas ---------------------------------------------------------

def correr_modulo(raiz: Path, *args: str) -> subprocess.CompletedProcess:
    entorno = {**os.environ, "PYTHONPATH": str(raiz / "src"), "PYTHONIOENCODING": "utf-8"}
    return subprocess.run([sys.executable, "-m", *args], cwd=raiz, env=entorno, capture_output=True,
                          encoding="utf-8", errors="replace")


def limpiar(raiz: Path, correr, log) -> None:
    r = correr(raiz, "laboratorio.datos.limpieza", "--raw", (AL_DIA / "raw").as_posix(),
               "--salida", (AL_DIA / "processed").as_posix())
    if r.returncode:
        raise Fallo(f"la limpieza falló: {_ultima_linea(r.stderr)}")
    log("c) limpieza hecha en data/al_dia/processed")


def _ultima_linea(texto: str) -> str:
    lineas = (texto or "").strip().splitlines()
    return lineas[-1] if lineas else "(sin mensaje)"


def ultimas_fechas(raiz: Path) -> dict[str, tuple[str, str]]:
    """{serie: (última fecha con dato, valor)} de los archivos que usa el sello."""
    proc = raiz / AL_DIA / "processed"
    out = {}
    with open(proc / "divisas.csv", encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            out[f"{r['divisa']}/COP"] = (r["fecha"], r["cop_por_unidad"])
    for archivo in ("externas_diario.csv", "tasas_diarias.csv"):
        with open(proc / archivo, encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                for c in ("brent_usd", "dolar_amplio", "fed_funds", "politica"):
                    if r.get(c):
                        out[c] = (r["fecha"], r[c])
    return out


# --- tasa de política -------------------------------------------------------------

def leer_portada(pagina: str) -> dict:
    """Tasa vigente y próxima decisión, del recuadro de indicadores de la portada del Banco."""
    texto = re.sub(r"(?s)<(script|style)\b.*?</\1>|<[^>]+>", " ", pagina)
    texto = re.sub(r"\s+", " ", html.unescape(texto))
    m = re.search(r"Tasa de interés de política Próxima decisión (\d{2}/\d{2}/\d{4}) "
                  r"(\d+(?:,\d+)?) ?% Vigente desde (\d{2}/\d{2}/\d{4})", texto)
    if not m:
        raise Fallo("la portada del Banco de la República no muestra la tasa (bloqueo a programas "
                    "o cambio de diseño)")

    def iso(x: str) -> str:
        return datetime.strptime(x, "%d/%m/%Y").date().isoformat()
    return {"tasa": float(m.group(2).replace(",", ".")), "vigente_desde": iso(m.group(3)),
            "proxima_decision": iso(m.group(1))}


def tasa_publicada(raiz: Path, hoy: date, bajar, log) -> dict:
    """Lectura de la tasa que vale hoy: la portada o, si no se puede, la última guardada. Una lectura
    caduca el día de la siguiente decisión: desde entonces hay que volver a leer."""
    guardada = raiz / AL_DIA / "politica_banrep.json"
    try:
        lectura = {**leer_portada(bajar(URL_BANREP).decode("utf-8", "replace")),
                   "leido": hoy.isoformat(), "origen": "portada de banrep.gov.co"}
    except Exception as e:
        log(f"tasa) AVISO: {e}")
        if not guardada.exists():
            raise Fallo("no hay tasa de política con la cual comparar; léela en banrep.gov.co y "
                        "regístrala con --confirmar-politica") from e
        lectura = json.loads(guardada.read_text(encoding="utf-8"))
    if hoy >= date.fromisoformat(lectura["proxima_decision"]):
        raise Fallo(f"la lectura de la tasa ({lectura['origen']}, {lectura['leido']}) es anterior a la "
                    f"decisión del {lectura['proxima_decision']}; lee el comunicado en banrep.gov.co y "
                    "registra la tasa con --confirmar-politica")
    _guardar(guardada, lectura)
    return lectura


def _guardar(ruta: Path, lectura: dict) -> None:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text(json.dumps(lectura, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def comprobar_politica(raiz: Path, hoy: date, bajar, log) -> str:
    """Texto para las notas del sello; lanza Fallo si la tasa no coincide o no se puede comprobar."""
    lectura = tasa_publicada(raiz, hoy, bajar, log)
    fecha, valor = ultimas_fechas(raiz)["politica"]
    if abs(float(valor) - lectura["tasa"]) > 1e-6:
        raise Fallo(f"la tasa de política publicada es {lectura['tasa']} % (vigente desde "
                    f"{lectura['vigente_desde']}) y los datos traen {float(valor)} % ({fecha}): hay que "
                    "reexportar SUAMECA a data/al_dia/raw/banrep_suameca_consolidado_AAAAMMDD.xlsx, "
                    "con fecha igual o posterior a la de vigencia")
    return (f"tasa de política {lectura['tasa']} %, igual a la publicada por el Banco de la República "
            f"(vigente desde {lectura['vigente_desde']}; {lectura['origen']}, leída el "
            f"{lectura['leido']}; próxima decisión {lectura['proxima_decision']})")


# --- d) y e) sello y subida -------------------------------------------------------

def _git(raiz: Path, *args: str) -> subprocess.CompletedProcess:
    # Sin preguntas en pantalla: en la tarea programada nadie las contestaría.
    entorno = {**os.environ, "GIT_TERMINAL_PROMPT": "0", "GCM_INTERACTIVE": "never"}
    return subprocess.run(["git", "-C", str(raiz), *args], env=entorno, capture_output=True,
                          encoding="utf-8", errors="replace")


def sellar(raiz: Path, notas: str, correr, log) -> bool:
    """True si selló; False si hoy no tocaba (ya hay sello esta semana o no es el día)."""
    r = correr(raiz, "laboratorio.pronostico", "sellar", "--notas-datos", notas)
    if r.returncode == 0:
        log(f"d) sellado: {_ultima_linea(r.stdout)}")
        return True
    mensaje = _ultima_linea(r.stderr)
    if mensaje.startswith("RuntimeError") and any(t in mensaje for t in NO_TOCA):
        log(f"d) hoy no toca sellar: {mensaje}")
        return False
    raise Fallo(f"el sello falló: {mensaje}")


def subir(raiz: Path, sello_nuevo: bool, log) -> None:
    """Sube la rama actual si hay un sello nuevo o uno cuya subida falló en una corrida anterior."""
    rama = _git(raiz, "branch", "--show-current").stdout.strip()
    if not sello_nuevo:
        pendientes = _git(raiz, "log", "--oneline", f"origin/{rama}..HEAD", "--", "pronosticos")
        if not rama or pendientes.returncode or not pendientes.stdout.strip():
            return
        log("e) hay un sello sin subir de una corrida anterior")
    if not rama:
        raise Fallo("el sello quedó en un commit, pero no hay una rama activa que subir")
    r = _git(raiz, "push", "origin", rama)
    if r.returncode:
        raise Fallo(f"el sello quedó en un commit local, pero git push falló: {r.stderr.strip()}")
    log(f"e) rama {rama} subida")


def ejecutar(raiz: Path = RAIZ, hoy: date | None = None, en_seco: bool = False,
             bajar=descargar, correr=correr_modulo) -> int:
    hoy = hoy or date.today()
    log = Registro(raiz / AL_DIA / "sello.log")
    log(f"== inicio{' (en seco, sin sellar)' if en_seco else ''} ==")
    try:
        sha = descargar_fuentes(raiz, hoy, bajar, log)
        cuando = datetime.now().astimezone().isoformat(timespec="minutes")
        manuales = copiar_manuales(raiz, log)
        limpiar(raiz, correr, log)
        for serie, (fecha, valor) in ultimas_fechas(raiz).items():
            log(f"c) {serie}: último dato {fecha} ({valor})")
        politica = comprobar_politica(raiz, hoy, bajar, log)
        log(f"tasa) {politica}")
        if en_seco:
            log("== fin: en seco, no se selló ==")
            return 0
        notas = (f"Descarga automática (herramientas/sello_semanal.py) del {cuando}, de las URL de "
                 "data/raw/MANIFEST.csv (TRM: API de datos.gov.co que reemplaza a rows.csv, pasada al "
                 "formato original). SHA-256 de los archivos guardados: " + "; ".join(f"{n} {h}" for n, h in sha.items())
                 + f". Exportados a mano: {', '.join(manuales)}. Comprobación: {politica}.")
        subir(raiz, sellar(raiz, notas, correr, log), log)
    except Fallo as e:
        log(f"AVISO: {e}")
        log("== fin con problemas ==")
        return 1
    except Exception as e:
        log(f"ERROR inesperado: {type(e).__name__}: {e}")
        log("== fin con problemas ==")
        return 1
    log("== fin ==")
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Sello semanal de pronósticos.")
    p.add_argument("--en-seco", action="store_true", help="hace todo menos sellar y subir")
    p.add_argument("--confirmar-politica", metavar="TASA",
                   help="registra a mano la tasa de política leída en banrep.gov.co, en %%, y termina")
    p.add_argument("--vigente-desde", type=date.fromisoformat, metavar="AAAA-MM-DD")
    p.add_argument("--proxima-decision", type=date.fromisoformat, metavar="AAAA-MM-DD")
    a = p.parse_args(argv)
    if a.confirmar_politica:
        if not (a.vigente_desde and a.proxima_decision):
            p.error("--confirmar-politica exige --vigente-desde y --proxima-decision")
        lectura = {"tasa": float(a.confirmar_politica.replace(",", ".")),
                   "vigente_desde": a.vigente_desde.isoformat(),
                   "proxima_decision": a.proxima_decision.isoformat(),
                   "leido": date.today().isoformat(), "origen": "lectura a mano en banrep.gov.co"}
        _guardar(RAIZ / AL_DIA / "politica_banrep.json", lectura)
        Registro(RAIZ / AL_DIA / "sello.log")(f"tasa) registrada a mano: {lectura}")
        return 0
    return ejecutar(en_seco=a.en_seco)


if __name__ == "__main__":
    if sys.stdout is not None:
        sys.stdout.reconfigure(errors="replace")
    raise SystemExit(main())
