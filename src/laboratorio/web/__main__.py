"""python -m laboratorio.web [--raiz .]: escribe web/datos.json y web/index.html."""
import argparse

from .generar import generar

p = argparse.ArgumentParser(prog="laboratorio.web", description=__doc__)
p.add_argument("--raiz", default=".")
for ruta in generar(p.parse_args().raiz):
    print(ruta)
