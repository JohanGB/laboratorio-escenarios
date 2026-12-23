"""Uso:
    python -m laboratorio.motor compra_dolares [--raiz .] [--autor analista]
                                               [--trayectorias 10000] [--semilla 20240501]
    python -m laboratorio.motor pagos_multidivisa [--raiz .] [--autor analista]
                                                  [--trayectorias 10000] [--semilla 20240501]
    python -m laboratorio.motor reproducir runs/<corrida>/ficha.json [--raiz .]
    python -m laboratorio.motor respaldo [--raiz .]
    python -m laboratorio.motor evidencia [--raiz .] [--sello pronosticos/AAAA-MM-DD.json]
    python -m laboratorio.motor respaldo_divisas [--raiz .]
(con PYTHONPATH=src, o tras `pip install -e .`)

`respaldo` resume la prueba final ya terminada en data/respaldo/prueba_final.json (una vez);
`respaldo_divisas` hace lo mismo con la evaluación multidivisa. `evidencia` escribe el semáforo
divisa × horizonte en reports/evidencia.md.
"""
from __future__ import annotations

import argparse
import sys

from .ficha import ArbolSucio, EntradaCambio


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="laboratorio.motor", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("compra_dolares", help="ejecuta el caso y escribe el reporte")
    a.add_argument("--raiz", default=".")
    a.add_argument("--autor", default="analista")
    a.add_argument("--actualizar-derivas", action="store_true",
                   help="reestima las derivas con los datos actuales (versión nueva del supuesto)")
    a.add_argument("--trayectorias", type=int, default=None,
                   help="trayectorias del Monte Carlo (por defecto 10000)")
    a.add_argument("--semilla", type=int, default=None, help="semilla del Monte Carlo")
    m = sub.add_parser("pagos_multidivisa", help="canasta de pagos en varias divisas")
    m.add_argument("--raiz", default=".")
    m.add_argument("--autor", default="analista")
    m.add_argument("--trayectorias", type=int, default=None, help="por defecto 10000")
    m.add_argument("--semilla", type=int, default=None)
    m.add_argument("--solo-supuestos", action="store_true", help="registra los supuestos que falten y termina")
    r = sub.add_parser("reproducir", help="reejecuta una ficha y compara el hash del resultado")
    r.add_argument("ficha")
    r.add_argument("--raiz", default=".")
    s = sub.add_parser("respaldo", help="resume la prueba final para las líneas de respaldo del caso")
    s.add_argument("--raiz", default=".")
    e = sub.add_parser("evidencia", help="semáforo de evidencia por divisa y horizonte")
    e.add_argument("--raiz", default=".")
    e.add_argument("--sello", default=None, help="archivo de pronosticos/ (por defecto, el último)")
    d = sub.add_parser("respaldo_divisas", help="resume la evaluación multidivisa para el semáforo")
    d.add_argument("--raiz", default=".")
    args = p.parse_args(argv)

    if args.cmd == "evidencia":
        from . import evidencia
        print(evidencia.generar(args.raiz, args.sello))
        return 0
    if args.cmd == "respaldo_divisas":
        from . import respaldo_divisas
        print(respaldo_divisas.generar(args.raiz))
        return 0

    if args.cmd == "respaldo":
        from . import respaldo
        ruta = respaldo.generar(args.raiz)
        r_ = respaldo.cargar(ruta)
        print(f"respaldo     {ruta}")
        print(f"sha256       {r_.hash}")
        for motor, por_h in r_.datos["cobertura"].items():
            print(motor + ": " + "  ".join(
                f"h={h} {v['cobertura']:.3f} (n ef. {v['n_efectivo']})"
                for h, v in sorted(por_h.items(), key=lambda kv: int(kv[0]))))
        for h, v in sorted(r_.datos["confirmatorias"].items(), key=lambda kv: int(kv[0])):
            print(f"confirmatoria h={h}: {v['campeon']} CRPS/base {v['relativo']:.3f} "
                  f"{'confirmada' if v['exito'] else 'no confirmada'}")
        for m, colas in r_.datos["var_h1"].items():
            print(m + " VaR h=1: " + "  ".join(
                f"{c} {v['tasa']:.4f} (p {v['p_kupiec']:.3f})" for c, v in colas.items()))
        post = r_.datos.get("posterior", {})
        for motor, por_h in post.get("asimetria", {}).items():
            print(f"{post['titulo']}, {motor}, bajo la mediana / bajo el límite / sobre el límite: "
                  + "  ".join(f"h={h} {v['bajo_mediana']['proporcion']:.3f}/"
                              f"{v['bajo_inferior']['proporcion']:.3f}/{v['sobre_superior']['proporcion']:.3f}"
                              for h, v in sorted(por_h.items(), key=lambda kv: int(kv[0]))))
        return 0

    from . import montecarlo
    from .casos import compra_dolares as caso, pagos_multidivisa as pagos
    if args.cmd == "pagos_multidivisa":
        if args.solo_supuestos:
            from pathlib import Path
            from .supuestos import Registro
            nuevos = [i for i, n in pagos.sembrar(Registro(Path(args.raiz) / "data/supuestos/registro.jsonl"),
                                                  args.autor) if n]
            print("supuestos nuevos:", ", ".join(nuevos) or "ninguno")
            return 0
        try:
            ficha, ruta_ficha, ruta_rep = pagos.ejecutar(
                args.raiz, args.autor, montecarlo.TRAYECTORIAS if args.trayectorias is None else args.trayectorias,
                montecarlo.SEMILLA if args.semilla is None else args.semilla)
        except ArbolSucio as e:
            print(str(e), file=sys.stderr)
            return 3
        print(f"corrida      {ficha.run_id}  etiqueta corrida-{ficha.run_id} en {ficha.commit}")
        print(f"ficha        {ruta_ficha}")
        print(f"reporte      {ruta_rep}")
        print(f"hash resultado  {ficha.hash_resultado}")
        return 0
    if args.cmd == "compra_dolares":
        try:
            ficha, ruta_ficha, ruta_rep = caso.ejecutar(
                args.raiz, args.autor, args.actualizar_derivas,
                montecarlo.TRAYECTORIAS if args.trayectorias is None else args.trayectorias,
                montecarlo.SEMILLA if args.semilla is None else args.semilla)
        except ArbolSucio as e:
            print(str(e), file=sys.stderr)
            return 3
        print(f"corrida      {ficha.run_id}")
        print(f"etiqueta     corrida-{ficha.run_id} en {ficha.commit}")
        print(f"ficha        {ruta_ficha}")
        print(f"reporte      {ruta_rep}")
        print(f"trayectorias {ficha.parametros['trayectorias']}  semilla {ficha.semilla}")
        print(f"hash datos      {ficha.hash_datos}")
        print(f"hash supuestos  {ficha.hash_supuestos}")
        print(f"hash código     {ficha.hash_codigo}")
        print(f"hash resultado  {ficha.hash_resultado}")
        return 0
    try:
        import json
        with open(args.ficha, encoding="utf-8") as f:
            modulo = {c.CASO: c for c in (caso, pagos)}[json.load(f)["caso"]]
        ok, nuevo = modulo.reproducir_corrida(args.ficha, args.raiz)
    except EntradaCambio as e:
        print(f"NO REPRODUCIBLE: {e}", file=sys.stderr)
        return 2
    print(("COINCIDE" if ok else "DIFIERE") + f"  hash resultado nuevo {nuevo}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
