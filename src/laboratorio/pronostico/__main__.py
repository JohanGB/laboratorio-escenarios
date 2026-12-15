"""PYTHONPATH=src python -m laboratorio.pronostico {sellar,evaluar}  (ver pronostico/sellos.py)"""
from __future__ import annotations

import argparse
from pathlib import Path

from .sellos import evaluar, sellar


def main() -> None:
    ap = argparse.ArgumentParser(prog="python -m laboratorio.pronostico")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("sellar", help="sella los pronósticos de hoy y hace commit")
    s.add_argument("--motivo-fuera-de-dia", default=None,
                   help="obligatorio si hoy no es el primer día hábil de la semana; queda en el sello")
    s.add_argument("--sin-commit", action="store_true", help="escribe el sello sin hacer commit")
    s.add_argument("--notas-datos", default=None, help="cómo se obtuvieron los datos al día; queda en el sello")
    sub.add_parser("evaluar", help="puntúa los sellos con horizonte vencido")
    a = ap.parse_args()
    raiz = Path(".")
    if a.cmd == "sellar":
        print(sellar(raiz, motivo_fuera_de_dia=a.motivo_fuera_de_dia, commit=not a.sin_commit,
                     notas_datos=a.notas_datos))
    else:
        print(evaluar(raiz))


if __name__ == "__main__":
    main()
