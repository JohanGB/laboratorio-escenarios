"""Prueba final: una sola corrida, atada al prerregistro (docs/prerregistro.md).

  PYTHONPATH=src python -m laboratorio.backtest final --hashes      (imprime los hashes actuales)
  PYTHONPATH=src python -m laboratorio.backtest final --verificar   (compara hashes y git; no corre)
  PYTHONPATH=src python -m laboratorio.backtest final               (corre; UNA sola vez)

Candados (R3):
- `cargar_prueba_final` es la ÚNICA función que entrega datos con fecha ≥ INICIO_PRUEBA_FINAL y
  solo lo hace si los hashes del código (src/**/*.py, con CRLF normalizado a LF), de los datos y
  del entorno (versiones de Python y de las bibliotecas numéricas) coinciden con los escritos en
  el prerregistro. Sin prerregistro, o con un byte de código o de datos distinto, falla.
- Git: `docs/prerregistro.md` debe ser idéntico al del commit etiquetado `prerregistro-final`,
  `src/` y `data/` deben ser idénticos a ese commit y no tener nada sin versionar. Así el
  prerregistro que se verifica es el que quedó fechado en la historia, no uno editado después.
  Una adenda (corregir un error de programa) es una etiqueta NUEVA `prerregistro-adenda-1`,
  `-2`…, en un commit posterior; vale la última y la original no se mueve ni se borra.
- Al empezar se escribe `runs/prueba_final/INICIADA.json` (hora, hashes, commits) ANTES de leer
  los datos. Una corrida interrumpida se puede reanudar: cada reanudación queda anotada ahí y un
  resultado en caché solo vale si se produjo con los mismos hashes; si no, ese modelo se repite.
  Reanudar con hashes distintos de los de la entrada anterior exige una adenda nueva cuya sección
  del prerregistro escriba esos hashes (`exigir_adenda`).
- La corrida completa deja `runs/prueba_final/HECHO.json`, con el SHA-256 de cada resultado; con
  ese archivo el comando se niega a correr otra vez. No existe opción para forzar. (Borrar el
  archivo a mano reabre el comando: es una puerta declarada en el prerregistro, no cerrada aquí.)
- La corrida no imprime cifras: solo el nombre y el estado de cada modelo y la ruta del reporte.
- Lo que se evalúa está fijado aquí (y por tanto dentro del hash): lista de modelos, hipótesis
  confirmatorias y motor del caso. El reporte (`reportes/prueba_final.py`) solo escribe esto.

Orígenes: desde el primer día de mercado ≥ INICIO_PRUEBA_FINAL hasta el último que permite el
embargo (n − 1 − h_max). Ventana expansiva: cada modelo se estima con toda la historia anterior
al origen (desarrollo incluido) y se reajusta con el mismo paso que en desarrollo.
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
from datetime import datetime
from pathlib import Path

import pandas as pd

from .catalogo import FABRICAS, FABRICAS_LARGOS
from .datos import Vista, construir_vista
from .ejecucion import correr_uno, hash_archivo, sha256_archivo
from .particion import INICIO_PRUEBA_FINAL

# ---- Fijado por el prerregistro (cambiar cualquier cosa cambia el hash del código) ----------------
MODELOS_FINAL = tuple(FABRICAS)                    # los 17 de la corrida corta
MODELOS_FINAL_LARGOS = tuple(FABRICAS_LARGOS)      # los 15 de la corrida larga (descriptiva)
# Hipótesis confirmatorias: (h, campeón de desarrollo, línea base de referencia en desarrollo).
# H1 en cada una: el campeón tiene menor CRPS esperado que la línea base (Diebold-Mariano
# unilateral). Las cuatro forman UNA familia: Holm, α = 0,05.
CONFIRMATORIAS = ((1, "lightgbm_cuantiles", "sim_hist_pond"),
                  (5, "ewma_0.94", "sim_hist_pond"),
                  (21, "ewma_0.94", "sim_hist_pond"),
                  (63, "ewma_0.94", "caminata_aleatoria"))
ALFA_CONFIRMATORIA = 0.05
MOTOR_CASO = "bootstrap_est_filtrado"              # motor del caso en todos sus horizontes
MOTOR_SENSIBILIDAD = "bootstrap_est"
# Horizontes en los que la advertencia de cobertura acompaña SIEMPRE a las cifras del caso, con
# su n efectivo, salga como salga la cobertura (pocas ventanas independientes).
HORIZONTES_ADVERTENCIA = (63, 126, 252)
# Episodios que se excluyen en la línea de sensibilidad de la confirmatoria de h = 1.
EPISODIOS = ("covid_2020", "estres_2022")

SALIDA_FINAL = Path("runs") / "prueba_final"
SALIDA_FINAL_LARGO = Path("runs") / "prueba_final_largo"
REPORTE_FINAL = Path("reports") / "prueba_final.md"
FIGURA_PIT = "prueba_final_pit.png"
PRERREGISTRO = Path("docs") / "prerregistro.md"
ETIQUETA = "prerregistro-final"                    # etiqueta de git del commit del prerregistro
PREFIJO_ADENDA = "prerregistro-adenda-"            # adendas: etiquetas nuevas -1, -2…; la original no se mueve
RUTAS_LIMPIAS = ("src", "data")                    # deben ser idénticas a ese commit y sin extras
ARCHIVOS_DATOS = ("trm.csv", "externas_diario.csv", "tasas_diarias.csv")
PAQUETES = ("numpy", "pandas", "scipy", "statsmodels", "arch", "lightgbm")
_CLAVE = re.compile(r"^- `(hash_codigo|hash_entorno|hash_[a-z_]+_csv)`: `([0-9a-f]+)`\s*$", re.M)


# M3 (Vektor FX): las funciones del candado aceptan, como parámetros opcionales, el prerregistro,
# la etiqueta, el prefijo de adendas, la carpeta de salida, los archivos de datos y los paquetes
# del entorno. Con los valores por defecto (None) usan las constantes de arriba y se comportan
# exactamente igual que antes; `final_divisas.py` las llama con las suyas.
def entorno(paquetes: tuple[str, ...] | None = None) -> dict[str, str]:
    """Versiones de Python y de las bibliotecas de las que dependen los números."""
    import platform
    from importlib.metadata import version
    paquetes = PAQUETES if paquetes is None else paquetes
    return {"python": platform.python_version(), **{p: version(p) for p in paquetes}}


def hash_entorno(paquetes: tuple[str, ...] | None = None) -> str:
    ent = entorno() if paquetes is None else entorno(paquetes)
    txt = ";".join(f"{k}={v}" for k, v in ent.items())
    return hashlib.sha256(txt.encode("utf-8")).hexdigest()[:16]


def hash_codigo(dir_src: str | Path | None = None) -> str:
    """SHA-256 de todos los `*.py` bajo `dir_src` (por defecto, el paquete instalado `src/`):
    ruta relativa (con /) + contenido, en orden alfabético de ruta. 64 hex.

    El contenido se hashea con los fines de línea CRLF convertidos a LF: el mismo código da el
    mismo hash en cualquier sistema y con cualquier configuración de git.
    """
    base = Path(dir_src) if dir_src else Path(__file__).resolve().parents[2]
    h = hashlib.sha256()
    archivos = sorted(base.rglob("*.py"), key=lambda p: p.relative_to(base).as_posix())
    if not archivos:
        raise FileNotFoundError(f"sin archivos .py en {base}")
    for p in archivos:
        h.update(p.relative_to(base).as_posix().encode("utf-8") + b"\0")
        h.update(p.read_bytes().replace(b"\r\n", b"\n") + b"\0")
    return h.hexdigest()


def clave_datos(archivo: str) -> str:
    return "hash_" + archivo.replace(".", "_")


def hashes_actuales(raiz: str | Path = ".", dir_src: str | Path | None = None,
                    archivos: tuple[str, ...] | None = None,
                    paquetes: tuple[str, ...] | None = None) -> dict[str, str]:
    proc = Path(raiz) / "data" / "processed"
    archivos = ARCHIVOS_DATOS if archivos is None else archivos
    return {"hash_codigo": hash_codigo(dir_src), "hash_entorno": hash_entorno(paquetes),
            **{clave_datos(a): hash_archivo(proc / a) for a in archivos}}


def leer_prerregistro(archivo: Path) -> dict[str, str]:
    """Líneas «- `clave`: `valor`» del prerregistro. Una clave repetida es un error."""
    if not archivo.exists():
        raise RuntimeError(f"no existe {archivo}: sin prerregistro no se abre la prueba final")
    pares = _CLAVE.findall(archivo.read_text(encoding="utf-8"))
    claves = [k for k, _ in pares]
    if len(set(claves)) != len(claves):
        raise RuntimeError("prerregistro con claves de hash repetidas")
    return dict(pares)


# ---- git ------------------------------------------------------------------------------------------
def _git(raiz: Path, *args: str) -> subprocess.CompletedProcess:
    try:
        return subprocess.run(["git", "-C", str(raiz), *args], capture_output=True, text=True,
                              encoding="utf-8", errors="replace")
    except OSError as e:
        raise RuntimeError("no se pudo ejecutar git: sin git no se abre la prueba final") from e


def _commit_de(raiz: Path, etiqueta: str) -> str | None:
    r = _git(raiz, "rev-parse", "--verify", "--quiet", f"refs/tags/{etiqueta}^{{commit}}")
    return r.stdout.strip() if r.returncode == 0 and r.stdout.strip() else None


def etiqueta_vigente(raiz: str | Path = ".", etiqueta: str | None = None,
                     prefijo: str | None = None) -> dict[str, str]:
    """Etiqueta que fecha el prerregistro vigente: la original o la última adenda.

    - `prerregistro-final` es la original: debe existir siempre; no se mueve ni se borra.
    - Una adenda (corrección de un error de programa) es una etiqueta NUEVA,
      `prerregistro-adenda-1`, `-2`…, numeradas sin saltos, cada una en un commit posterior al
      de la etiqueta anterior. Vale la de número más alto.
    Devuelve {"etiqueta", "commit_prerregistro", "commit_etiqueta_original"}.
    """
    raiz = Path(raiz)
    ETIQUETA_ = ETIQUETA if etiqueta is None else etiqueta
    PREFIJO_ = PREFIJO_ADENDA if prefijo is None else prefijo
    r = _git(raiz, "rev-parse", "--show-prefix")
    if r.returncode != 0 or r.stdout.strip():
        raise RuntimeError(f"{raiz.resolve()} no es la raíz de un repositorio git: sin historia "
                           "que feche el prerregistro no se abre la prueba final")
    original = _commit_de(raiz, ETIQUETA_)
    if original is None:
        raise RuntimeError(f"no existe la etiqueta de git «{ETIQUETA_}»: el prerregistro debe estar "
                           "en un commit etiquetado antes de abrir la prueba final (y esa "
                           "etiqueta no se borra aunque haya adendas)")
    numeros = []
    for nombre in _git(raiz, "tag", "-l", PREFIJO_ + "*").stdout.split():
        m = re.fullmatch(re.escape(PREFIJO_) + r"([1-9][0-9]*)", nombre)
        if m is None:
            raise RuntimeError(f"etiqueta de adenda con nombre inválido: «{nombre}» (se espera "
                               f"{PREFIJO_}1, {PREFIJO_}2…)")
        numeros.append(int(m.group(1)))
    numeros.sort()
    if numeros != list(range(1, len(numeros) + 1)):
        raise RuntimeError(f"las adendas no son consecutivas desde 1 (hay {numeros}): falta alguna "
                           "etiqueta; las adendas no se borran")
    cadena = [(ETIQUETA_, original)] + [(f"{PREFIJO_}{k}", _commit_de(raiz, f"{PREFIJO_}{k}"))
                                       for k in numeros]
    for (antes, c_antes), (despues, c_despues) in zip(cadena, cadena[1:]):
        if (c_despues is None or c_despues == c_antes
                or _git(raiz, "merge-base", "--is-ancestor", c_antes, c_despues).returncode != 0):
            raise RuntimeError(f"«{despues}» no está en un commit posterior al de «{antes}»: una "
                               "adenda es un commit nuevo sobre el prerregistro anterior")
    etiqueta, commit = cadena[-1]
    return {"etiqueta": etiqueta, "commit_prerregistro": commit, "commit_etiqueta_original": original}


def verificar_git(raiz: str | Path = ".", prerregistro: Path | None = None,
                  etiqueta: str | None = None, prefijo: str | None = None) -> dict[str, str]:
    """Exige que el prerregistro, `src/` y `data/` sean los del commit de la etiqueta vigente.

    1. `raiz` es la raíz de un repositorio git y existe la etiqueta `prerregistro-final`
       (más, si las hay, las adendas: ver `etiqueta_vigente`).
    2. El commit vigente contiene docs/prerregistro.md y el archivo actual es idéntico
       (git diff --quiet).
    3. `src/` y `data/` son idénticos a ese commit y no tienen archivos sin versionar
       (los ignorados, como data/processed/, los cubren los hashes, no git).
    Devuelve lo mismo que `etiqueta_vigente`.
    """
    raiz = Path(raiz)
    vigente = etiqueta_vigente(raiz, etiqueta, prefijo)
    etiqueta, commit = vigente["etiqueta"], vigente["commit_prerregistro"]
    pre = (PRERREGISTRO if prerregistro is None else prerregistro).as_posix()
    if _git(raiz, "cat-file", "-e", f"{commit}:{pre}").returncode != 0:
        raise RuntimeError(f"el commit etiquetado «{etiqueta}» no contiene {pre}")
    malos = []
    if _git(raiz, "diff", "--quiet", commit, "--", pre).returncode != 0:
        malos.append(f"{pre} no coincide con el del commit etiquetado «{etiqueta}»")
    if _git(raiz, "diff", "--quiet", commit, "--", *RUTAS_LIMPIAS).returncode != 0:
        malos.append(f"{' y '.join(ruta + '/' for ruta in RUTAS_LIMPIAS)} no coinciden con el commit "
                     f"etiquetado «{etiqueta}»")
    s = _git(raiz, "status", "--porcelain", "--untracked-files=all", "--", *RUTAS_LIMPIAS)
    if s.returncode != 0:
        malos.append("git status falló: " + s.stderr.strip())
    elif s.stdout.strip():
        malos.append("árbol sucio (cambios o archivos sin versionar): "
                     + "; ".join(linea.strip() for linea in s.stdout.splitlines()[:10]))
    if malos:
        raise RuntimeError("git no coincide con el prerregistro; NO se corre nada:\n  "
                           + "\n  ".join(malos))
    return vigente


def verificar_prerregistro(raiz: str | Path = ".", dir_src: str | Path | None = None,
                           prerregistro: Path | None = None, archivos: tuple[str, ...] | None = None,
                           paquetes: tuple[str, ...] | None = None, etiqueta: str | None = None,
                           prefijo: str | None = None) -> dict[str, str]:
    """Devuelve los hashes si TODOS coinciden con el prerregistro y git está en orden; si no, falla.

    No lee ningún dato: solo bytes para los hashes y el estado de git (`verificar_git`).
    """
    registrado = leer_prerregistro(Path(raiz) / (PRERREGISTRO if prerregistro is None else prerregistro))
    actual = hashes_actuales(raiz, dir_src, archivos, paquetes)
    malos = [f"{k}: prerregistro {registrado.get(k, 'AUSENTE')} ≠ actual {v}"
             for k, v in actual.items() if registrado.get(k) != v]
    if malos:
        raise RuntimeError("los hashes no coinciden con el prerregistro; NO se corre nada:\n  "
                           + "\n  ".join(malos))
    verificar_git(raiz, prerregistro, etiqueta, prefijo)
    return actual


def cargar_prueba_final(raiz: str | Path = ".", dir_src: str | Path | None = None) -> tuple[Vista, int]:
    """(vista con TODA la historia, índice del primer origen de la prueba final).

    Verifica el prerregistro antes de leer un solo dato posterior al corte.
    """
    verificar_prerregistro(raiz, dir_src)
    proc = Path(raiz) / "data" / "processed"
    trm = pd.read_csv(proc / "trm.csv", parse_dates=["fecha"], index_col="fecha")
    ext = pd.read_csv(proc / "externas_diario.csv", parse_dates=["fecha"], index_col="fecha")
    tas = pd.read_csv(proc / "tasas_diarias.csv", parse_dates=["fecha"], index_col="fecha")
    externas = pd.concat([ext[["brent_usd", "dolar_amplio", "fed_funds"]], tas[["politica"]]],
                         axis=1, sort=True)
    vista = construir_vista(trm, externas)
    primero = int(vista.fechas.searchsorted(pd.Timestamp(INICIO_PRUEBA_FINAL)))
    if primero >= vista.n:
        raise RuntimeError("no hay datos posteriores al corte de la prueba final")
    return vista, primero


# ---- corrida única --------------------------------------------------------------------------------
def _ahora() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def seccion_adenda(texto: str, numero: int) -> str | None:
    """Cuerpo de la sección «## … Adenda N …» del prerregistro (hasta el siguiente «## »), o None."""
    m = re.search(rf"^## [^\n]*\bAdenda {numero}\b[^\n]*\n(.*?)(?=^## |\Z)", texto, re.M | re.S)
    return m.group(1) if m else None


def exigir_adenda(raiz: Path, anterior: dict, hashes: dict[str, str], commits: dict[str, str],
                  prerregistro: Path | None = None, prefijo: str | None = None) -> None:
    """Reanudar con hashes distintos de la entrada anterior de INICIADA.json solo vale si la
    etiqueta vigente es una adenda nueva y su sección en el prerregistro («## … Adenda N …»)
    escribe cada hash que cambió. Si no, no se corre nada (se llama antes de leer datos)."""
    cambiados = {k: v for k, v in hashes.items() if anterior.get(k) != v}
    if not cambiados:
        return
    PREFIJO_ = PREFIJO_ADENDA if prefijo is None else prefijo
    PRE_ = PRERREGISTRO if prerregistro is None else prerregistro
    etiqueta = commits.get("etiqueta", "")
    if not etiqueta.startswith(PREFIJO_) or etiqueta == anterior.get("etiqueta"):
        raise RuntimeError(f"reanudación con hashes nuevos ({', '.join(cambiados)}) sin una adenda "
                           f"nueva: hace falta una etiqueta {PREFIJO_}N posterior a "
                           f"«{anterior.get('etiqueta')}»; NO se corre nada")
    numero = int(etiqueta[len(PREFIJO_):])
    cuerpo = seccion_adenda((raiz / PRE_).read_text(encoding="utf-8"), numero)
    faltan = [k for k, v in cambiados.items() if cuerpo is None or v not in cuerpo]
    if faltan:
        raise RuntimeError(f"el prerregistro no lista en la sección «Adenda {numero}» los hashes "
                           f"nuevos de {', '.join(faltan)}; NO se corre nada")


def registrar_inicio(raiz: Path, hashes: dict[str, str], commits: dict[str, str],
                     salida: Path | None = None, etiqueta: str | None = None,
                     prefijo: str | None = None, prerregistro: Path | None = None,
                     paquetes: tuple[str, ...] | None = None) -> dict:
    """Escribe (o amplía) runs/prueba_final/INICIADA.json: la prueba final quedó abierta.

    La primera vez guarda hora, hashes, entorno, etiqueta vigente y commits. Si ya existe
    (reanudación de una corrida interrumpida) no se pisa: se agrega una entrada a
    «reanudaciones». Ilegible = error. Si la etiqueta original ya no apunta al commit que quedó
    anotado al abrir la prueba, alguien la movió: no se corre nada.
    """
    archivo = raiz / (SALIDA_FINAL if salida is None else salida) / "INICIADA.json"
    ent = entorno() if paquetes is None else entorno(paquetes)
    ETIQUETA_ = ETIQUETA if etiqueta is None else etiqueta
    PREFIJO_ = PREFIJO_ADENDA if prefijo is None else prefijo
    entrada = {**commits, **hashes, "entorno": ent}
    if archivo.exists():
        try:
            reg = json.loads(archivo.read_text(encoding="utf-8"))
        except ValueError as e:
            raise RuntimeError(f"{archivo} está dañado; no se corre nada hasta aclararlo") from e
        if not isinstance(reg, dict) or "iniciada" not in reg:
            raise RuntimeError(f"{archivo} no tiene el formato esperado; no se corre nada")
        if reg.get("commit_etiqueta_original") != commits.get("commit_etiqueta_original"):
            raise RuntimeError(f"la etiqueta «{ETIQUETA_}» se movió desde que se abrió la prueba "
                               f"(estaba en {reg.get('commit_etiqueta_original')}): la original no "
                               f"se mueve; una adenda es una etiqueta nueva {PREFIJO_}N")
        exigir_adenda(raiz, (reg.get("reanudaciones") or [reg])[-1], hashes, commits,
                      prerregistro, prefijo)
        reg.setdefault("reanudaciones", []).append({"hora": _ahora(), **entrada})
    else:
        archivo.parent.mkdir(parents=True, exist_ok=True)
        reg = {"iniciada": _ahora(), **entrada, "reanudaciones": []}
    archivo.write_text(json.dumps(reg, indent=2, ensure_ascii=False), encoding="utf-8")
    return reg


def sha256_resultados(raiz: Path) -> dict[str, str]:
    """Ruta relativa (con /) → SHA-256 de cada archivo de resultados de la prueba final:
    todo lo que hay en runs/prueba_final/ y runs/prueba_final_largo/ (menos HECHO.json), el
    reporte y su figura."""
    archivos = [p for carpeta in (SALIDA_FINAL, SALIDA_FINAL_LARGO) if (raiz / carpeta).exists()
                for p in (raiz / carpeta).rglob("*") if p.is_file() and p.name != "HECHO.json"]
    archivos += [p for p in (raiz / REPORTE_FINAL, raiz / REPORTE_FINAL.parent / "figs" / FIGURA_PIT)
                 if p.exists()]
    return {p.relative_to(raiz).as_posix(): sha256_archivo(p)
            for p in sorted(archivos, key=lambda p: p.relative_to(raiz).as_posix())}


def correr_final(raiz: str | Path = ".", dir_src: str | Path | None = None,
                 catalogo: dict | None = None, catalogo_largo: dict | None = None,
                 confirmatorias=None) -> Path:
    """Corre la prueba final completa y escribe reports/prueba_final.md. Una sola vez.

    `catalogo`, `catalogo_largo` y `confirmatorias` existen solo para las pruebas con datos
    sintéticos; el comando usa siempre los fijados arriba.
    """
    from ..reportes.prueba_final import generar
    raiz = Path(raiz)
    hecho = raiz / SALIDA_FINAL / "HECHO.json"
    if hecho.exists():
        raise RuntimeError(f"la prueba final ya se corrió ({hecho}); no se repite. Cualquier "
                           "cálculo nuevo es «análisis posterior (no confirmatorio)».")
    hashes = verificar_prerregistro(raiz, dir_src)          # hashes y git; todavía sin leer datos
    commits = {**verificar_git(raiz), "commit_head": _git(raiz, "rev-parse", "HEAD").stdout.strip()}
    inicio = registrar_inicio(raiz, hashes, commits)
    vista, primero = cargar_prueba_final(raiz, dir_src)
    cat = {m: FABRICAS[m] for m in MODELOS_FINAL} if catalogo is None else catalogo
    cat_l = {m: FABRICAS_LARGOS[m] for m in MODELOS_FINAL_LARGOS} if catalogo_largo is None else catalogo_largo
    extra = {"prueba_final": True, **hashes}
    for nombre in cat:
        correr_uno(nombre, cat, vista, raiz / SALIDA_FINAL, raiz, primero=primero, extra=extra,
                   exigir=extra, silencioso=True)
    for nombre in cat_l:
        correr_uno(nombre, cat_l, vista, raiz / SALIDA_FINAL_LARGO, raiz, largo=True,
                   primero=primero, extra=extra, exigir=extra, silencioso=True)
    salida = generar(raiz, confirmatorias=CONFIRMATORIAS if confirmatorias is None else confirmatorias)
    hecho.write_text(json.dumps({"iniciada": inicio["iniciada"], "terminada": _ahora(),
                                 "reanudaciones": len(inicio["reanudaciones"]),
                                 "modelos": list(cat), "modelos_largos": list(cat_l),
                                 **commits, **hashes, "sha256": sha256_resultados(raiz)},
                                indent=2, ensure_ascii=False), encoding="utf-8")
    return salida


def lineas_hashes(raiz: str | Path = ".", dir_src: str | Path | None = None) -> list[str]:
    """Las líneas que van en la sección de hashes del prerregistro (no lee datos: solo bytes)."""
    return [f"- `{k}`: `{v}`" for k, v in hashes_actuales(raiz, dir_src).items()]


def main_final(raiz: Path, solo_verificar: bool = False, solo_hashes: bool = False) -> None:
    """Salida del comando: hashes y commit verificados, estado de cada modelo y ruta del
    reporte. Nunca una cifra de resultados (están en el reporte y en los .json)."""
    if solo_hashes:
        for linea in lineas_hashes(raiz):
            print(linea)
        print("Entorno: " + ", ".join(f"{k} {v}" for k, v in entorno().items()) + ".")
        return
    hashes = verificar_prerregistro(raiz)
    print("prerregistro verificado:")
    for k, v in hashes.items():
        print(f"  {k}: {v}")
    print("  entorno: " + ", ".join(f"{k} {v}" for k, v in entorno().items()))
    vigente = verificar_git(raiz)
    print(f"  commit etiquetado «{vigente['etiqueta']}»: {vigente['commit_prerregistro']}")
    if solo_verificar:
        return
    print(correr_final(raiz))
