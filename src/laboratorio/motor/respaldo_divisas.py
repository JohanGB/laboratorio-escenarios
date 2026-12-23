"""Respaldo fuera de muestra de las divisas de M3 (EUR, MXN, JPY, CNY, CHF, BRL).

Igual que `respaldo.generar` para la TRM: resume UNA vez una evaluación ya cerrada
(runs/prueba_multidivisa*, con HECHO.json) en un archivo pequeño y versionado,
`data/respaldo/prueba_multidivisa.json`, con las mismas funciones del reporte publicado
(`confirmar_familia`, `cobertura_motor`). No calcula nada nuevo ni elige nada. Antes de leer
comprueba el SHA-256 de cada resultado contra HECHO.json.
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from .ficha import hash_archivo, normalizar
from .respaldo import CAMPOS_COBERTURA

ARCHIVO = "respaldo/prueba_multidivisa.json"
RUTA = Path("data") / "respaldo" / "prueba_multidivisa.json"
CAMPOS_CONFIRMATORIA = ("relativo", "p_holm", "n", "exito")


def _verificar(raiz: Path, hecho: dict) -> None:
    for nombre, esperado in hecho["sha256"].items():
        ruta = raiz / nombre
        if not nombre.startswith("runs/"):       # reporte y figuras: no se leen aquí
            continue
        if not ruta.exists():
            raise FileNotFoundError(f"falta {nombre}: los .csv.gz no están en git (docs/reproduccion.md)")
        if hash_archivo(ruta) != esperado:
            raise ValueError(f"{nombre} no coincide con el SHA-256 de HECHO.json")


def generar(raiz: str | Path = ".") -> Path:
    from ..backtest.final_divisas import SALIDA, SALIDA_LARGO
    from ..backtest.multidivisa import CANASTA, CANDIDATO, H_CONFIRMATORIO, LINEA_BASE, MOTOR_PRINCIPAL
    from ..reportes.fase2 import cargar as cargar_resultados
    from ..reportes.prueba_final import NOMINAL_MOTOR, cobertura_motor
    from ..reportes.prueba_multidivisa import cobertura_canasta, confirmar_familia

    raiz = Path(raiz)
    ruta_hecho = raiz / SALIDA / "HECHO.json"
    if not ruta_hecho.exists():
        raise FileNotFoundError(f"no existe {ruta_hecho}: la evaluación multidivisa no ha terminado")
    hecho = json.loads(ruta_hecho.read_text(encoding="utf-8"))
    _verificar(raiz, hecho)
    res = {d: cargar_resultados(raiz / SALIDA / d)[0] for d in hecho["divisas"]}
    cobertura = {}
    for d in hecho["divisas"]:
        largo = cargar_resultados(raiz / SALIDA_LARGO / d)[0]
        cobertura[d] = {str(int(r.h)): {k: getattr(r, k) for k in CAMPOS_COBERTURA}
                        for r in cobertura_motor(res[d], largo, MOTOR_PRINCIPAL).itertuples()}
    conf = {r.divisa: {str(H_CONFIRMATORIO): {k: getattr(r, k) for k in CAMPOS_CONFIRMATORIA}
                       | {"campeon": CANDIDATO, "base": LINEA_BASE}}
            for r in confirmar_familia(res).itertuples()}
    canasta = {}
    for f in cobertura_canasta(pd.read_csv(raiz / SALIDA / "canasta.csv.gz")).itertuples():
        canasta.setdefault(f.variante, {})[str(int(f.h))] = {k: getattr(f, k) for k in CAMPOS_COBERTURA}
    datos = {"fuente": f"{SALIDA.as_posix()} y {SALIDA_LARGO.as_posix()}",
             "sha256_hecho": hash_archivo(ruta_hecho), "hash_codigo": hecho["hash_codigo"],
             "hash_divisas_csv": hecho["hash_divisas_csv"], "nominal": NOMINAL_MOTOR,
             "motor": MOTOR_PRINCIPAL, "cobertura": cobertura, "confirmatorias": conf,
             "canasta": {"pesos": CANASTA, "cobertura": canasta}}
    destino = raiz / RUTA
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(json.dumps(normalizar(datos), ensure_ascii=False, indent=1, sort_keys=True) + "\n",
                       encoding="utf-8", newline="\n")
    return destino
