"""Datos y página de Vektor FX (M6). Solo cuantiles y resúmenes: ninguna trayectoria sale de aquí.

Qué alimenta cada pestaña:
- El rango: el último pronóstico sellado (`pronosticos/`), sin volver a pronosticar. La mediana entra
  al archivo solo en las casillas respaldadas (`evidencia.proyectar`): la página no puede mostrar lo
  que no recibe. La historia sale de los datos al día si existen; si no, se conserva la publicada.
- Comparar estrategias: la ficha vigente de `pagos_multidivisa`, con la cuadrícula de cuantiles del costo
  en cuotas. Toda mezcla es lineal en ese costo, así que la página recalcula sin las trayectorias.
- Cómo se mueven juntas: correlaciones de rendimientos por periodo (data/processed).
- Qué tan confiable es: el semáforo de evidencia.
"""
from __future__ import annotations

import base64
import json
import math
from pathlib import Path

import numpy as np
import pandas as pd

from ..motor import evidencia as ev
from ..motor.casos import pagos_multidivisa as pagos
from ..motor.conjunto import muestra_comun, rendimientos_muestra, vistas_divisas
from ..motor.ficha import cargar, normalizar
from ..motor.supuestos import Registro

VERSION = 1
AQUI = Path(__file__).parent
CARPETA = Path("web")
AL_DIA = Path("data/al_dia/processed/divisas.csv")
REPO = "https://github.com/JohanGB/laboratorio-escenarios/blob/main/"
DATOS_EN_LINEA = "https://raw.githubusercontent.com/JohanGB/laboratorio-escenarios/main/web/datos.json"
OBSERVACIONES = 252
NOMBRES = {"USD": ("un dólar", "Dólar"), "EUR": ("un euro", "Euro"), "MXN": ("un peso mexicano", "Peso mexicano"),
           "JPY": ("un yen", "Yen"), "CNY": ("un yuan", "Yuan"), "CHF": ("un franco suizo", "Franco suizo"),
           "BRL": ("un real", "Real")}
BANDAS = {"p2_5": 0.025, "p25": 0.25, "p75": 0.75, "p97_5": 0.975}
PERIODOS = (("Todo", None, None), ("2005 a 2012", None, "2012-12-31"), ("2013 a 2019", "2013-01-01", "2019-12-31"),
            ("2020 a 2026", "2020-01-01", None))
ENLACES = (
    ("Prueba final del dólar", "reports/prueba_final.md", "Hipótesis fijadas antes de abrir los datos; corrida una vez."),
    ("Prueba de las otras seis divisas", "reports/prueba_multidivisa.md", "Cinco de seis confirmadas a un día."),
    ("Prerregistro del dólar", "docs/prerregistro.md", "Qué se iba a probar, escrito antes."),
    ("Prerregistro multidivisa", "docs/prerregistro_multidivisa.md", "Incluye las reglas de los pronósticos sellados."),
    ("Auditoría independiente", "docs/auditoria_independiente.md", "Errores encontrados y qué se hizo con ellos."),
    ("Semáforo con sus cifras", "reports/evidencia.md", "Cada número con su fuente y su huella."),
    ("Caso de los pagos", "reports/pagos_multidivisa.md", "El reporte completo de la pestaña de estrategias."),
)


def _sig(x: float, n: int = 6) -> float:
    return float(f"{x:.{n}g}")


def _rango(sello: dict, casillas: dict) -> dict:
    out = {}
    for d in [d for d in NOMBRES if d in sello["divisas"]]:
        v = sello["divisas"][d]
        horizontes = {}
        for h, p in v["horizontes"].items():
            q = {round(float(n), 6): x for n, x in zip(sello["niveles"], p["q"], strict=True)}
            fila = {k: _sig(v["nivel_cop"] * math.exp(q[n])) for k, n in BANDAS.items()}
            central = ev.proyectar(casillas[(d, int(h))], p["modelo"], sello["niveles"], p["q"], v["nivel_cop"])
            if "mediana" in central:
                fila["mediana"] = _sig(central["mediana"])
            horizontes[h] = fila | {"modelo": p["modelo"]}
        out[d] = {"frase": NOMBRES[d][0], "nombre": NOMBRES[d][1], "nivel": _sig(v["nivel_cop"]), "origen": v["origen"],
                  "horizontes": horizontes}
    return out


def _historia(raiz: Path, sello: dict, previa: dict | None) -> dict:
    """Últimos niveles X/COP hasta el origen del sello. Sin datos al día se conserva la ya publicada."""
    ruta = raiz / AL_DIA
    if not ruta.exists():
        if previa is None:
            raise FileNotFoundError(f"no hay {AL_DIA} ni una historia publicada en web/datos.json")
        return previa
    vistas, out = vistas_divisas(pd.read_csv(ruta)), {}
    for d in NOMBRES:
        s = vistas[d]["cop_por_unidad"]
        s = s[s.index <= pd.Timestamp(sello["divisas"][d]["origen"])].tail(OBSERVACIONES)
        out[d] = [[str(f.date()), _sig(x)] for f, x in s.items()]
    return out


def _evidencia(casillas: dict) -> dict:
    out = {}
    for (d, h), c in casillas.items():
        x = c.cifras
        fila = {"estado": c.estado, "motivo": c.motivo}
        if "cobertura" in x:
            fila |= {"cobertura": _sig(x["cobertura"].valor, 4), "ventanas": x["n_efectivo"].valor}
        out.setdefault(d, {})[str(h)] = fila
    return out


def _pagos(raiz: Path) -> dict:
    fichas = [cargar(p) for p in raiz.glob("runs/*/ficha.json")]
    f = max((f for f in fichas if f.caso == pagos.CASO), key=lambda f: f.creada_en)
    datos = pagos.DatosDivisas(raiz / "data/processed", raiz / "data/raw")
    c = Registro(raiz / "data/supuestos/registro.jsonl").conjunto(f.pins_supuestos)
    montos = {i.split(".")[2].upper(): c.valor(i) for i in c.pins if i.startswith("pagos.monto.")}
    e = pagos.escenarios(datos.vistas, montos, int(c.valor("pagos.meses")), f.parametros["trayectorias"], f.semilla)
    r = json.loads((raiz / "runs" / f.run_id / "resultado.json").read_text(encoding="utf-8"))
    rejilla = np.linspace(0, 1, 1001)
    return {"corrida": f.run_id, "fecha": f.parametros["hasta"], "meses": int(c.valor("pagos.meses")),
            "montos": {d: {"monto": m, "nivel": _sig(r[f"nivel.{d}"]), "prima": r[f"prima.{d}"]} for d, m in montos.items()},
            "costo_hoy": round(r["costo_hoy"]), "forward": round(r["forward.costo"]), "margen": r["margen"],
            "tolerancia": r["tolerancia"], "mezclas": list(pagos.MEZCLAS),
            "metodos": {v: pagos.NOMBRE[v] for v in pagos.VARIANTES},
            # cuantiles 0, 0,001, …, 1 del costo de comprar todo en cuotas, en miles de pesos
            "cuotas": {v: [round(x / 1e3, 1) for x in np.quantile(e.cuotas[v], rejilla)] for v in pagos.VARIANTES}}


def _correlaciones(raiz: Path) -> dict:
    vistas = vistas_divisas(pd.read_csv(raiz / "data/processed/divisas.csv"))
    divisas = list(NOMBRES)
    r = rendimientos_muestra(vistas, divisas, muestra_comun(vistas, divisas))
    periodos = []
    for nombre, a, b in PERIODOS:
        x = r.loc[a:b]
        periodos.append({"nombre": nombre, "desde": str(x.index[0].date()), "hasta": str(x.index[-1].date()), "n": len(x),
                         "matriz": [[round(float(v), 2) for v in fila] for fila in x.corr().to_numpy()]})
    return {"divisas": divisas, "periodos": periodos}


def construir(raiz: str | Path = ".", previa: dict | None = None) -> dict:
    raiz = Path(raiz)
    ruta_sello = ev.ultimo_sello(raiz)
    sello = json.loads(ruta_sello.read_text(encoding="utf-8"))
    casillas = ev.tabla(raiz)
    return normalizar({
        "version": VERSION, "aviso": ev.AVISO, "sello": sello["fecha_sello"],
        "enlace_sello": REPO + f"pronosticos/{ruta_sello.name}", "rango": _rango(sello, casillas),
        "historia": _historia(raiz, sello, (previa or {}).get("historia")), "evidencia": _evidencia(casillas),
        "pagos": _pagos(raiz), "correlaciones": _correlaciones(raiz),
        "enlaces": [{"titulo": t, "url": REPO + u, "que": q} for t, u, q in ENLACES]})


def pagina(datos: dict) -> str:
    fuente = base64.b64encode((AQUI / "ibmplexsans.woff2").read_bytes()).decode()
    # «</» escapado: ningún texto de los datos puede cerrar la etiqueta <script>
    incrustados = json.dumps(datos, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = (AQUI / "plantilla.html").read_text(encoding="utf-8")
    for marca, valor in (("/*FUENTE*/", fuente), ("/*EN_LINEA*/", DATOS_EN_LINEA), ("/*DATOS*/", incrustados)):
        if html.count(marca) != 1:
            raise ValueError(f"la plantilla debe tener {marca} una vez")
        html = html.replace(marca, valor)
    return html


def generar(raiz: str | Path = ".") -> tuple[Path, Path]:
    raiz = Path(raiz)
    carpeta = raiz / CARPETA
    carpeta.mkdir(exist_ok=True)
    ruta = carpeta / "datos.json"
    previa = json.loads(ruta.read_text(encoding="utf-8")) if ruta.exists() else None
    datos = construir(raiz, previa)
    ruta.write_text(json.dumps(datos, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n")
    (carpeta / "index.html").write_text(pagina(datos), encoding="utf-8", newline="\n")
    return ruta, carpeta / "index.html"
