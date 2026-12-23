"""¿Tiene sello la semana en curso? Lo usa .github/workflows/sello.yml. Solo biblioteca estándar.

  python herramientas/sello_de_la_semana.py --existe   # imprime «si» o «no»
  python herramientas/sello_de_la_semana.py --exigir   # termina con 1 si ya pasó o es el primer
                                                       # día hábil y la semana sigue sin sello
"""
from __future__ import annotations

import ast
import sys
from datetime import date, timedelta
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def festivos(raiz: Path = RAIZ) -> set[date]:
    """La lista FESTIVOS de laboratorio.pronostico.sellos, leída sin importar sus dependencias."""
    arbol = ast.parse((raiz / "src/laboratorio/pronostico/sellos.py").read_text(encoding="utf-8"))
    (nodo,) = [n for n in arbol.body if isinstance(n, ast.Assign)
               and getattr(n.targets[0], "id", "") == "FESTIVOS"]
    return {date.fromisoformat(c.value) for c in ast.walk(nodo.value)
            if isinstance(c, ast.Constant) and isinstance(c.value, str)}


def existe(hoy: date, raiz: Path = RAIZ) -> bool:
    return any(date.fromisoformat(p.stem).isocalendar()[:2] == hoy.isocalendar()[:2]
               for p in (raiz / "pronosticos").glob("*.json"))


def se_debe(hoy: date, dias_festivos: set[date]) -> bool:
    """True desde el primer día hábil de la semana."""
    lunes = hoy - timedelta(days=hoy.weekday())
    habiles = [d for d in (lunes + timedelta(days=i) for i in range(5)) if d not in dias_festivos]
    return bool(habiles) and hoy >= habiles[0]


def main(argv: list[str]) -> int:
    hoy = date.today()
    if argv == ["--existe"]:
        print("si" if existe(hoy) else "no")
        return 0
    if argv == ["--exigir"]:
        if se_debe(hoy, festivos()) and not existe(hoy):
            print(f"La semana de {hoy} no tiene sello.")
            return 1
        print("En orden.")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
