# Estado
Vektor FX (fases M0-M7, docs/prompts/PROMPT_VEKTOR_FX.md). M0, M1 y M2 cerrados y fusionados (PR #1-#5). Cada fase: rama + PR, CI en verde, merge sin squash. Decisiones en docs/decisiones.md.
- **M3 (8/9-dic)**: autor dijo «sí» a las 11 preguntas. Prerregistro CERRADO en `docs/prerregistro_multidivisa.md`, etiqueta `prerregistro-multidivisa` (rama `m3-prerregistro-borrador`, PR #6). Desarrollo < 2020 en reports/m3_desarrollo.md (LightGBM mejor a h=1 en 6/6, evidencia en 5; EUR p = 0,059).
- Código: `backtest/multidivisa.py` (constantes), `final_divisas.py` (corrida única con el candado de `final.py` parametrizado, scikit-learn en el hash de entorno, canasta), `datos_divisas.py`, `reportes/prueba_multidivisa.py` y `m3_desarrollo.py`. Pruebas del candado solo con datos sintéticos.
- Entorno de la corrida: nube de la sesión (Linux, Python 3.13.18), `requirements-prueba-multidivisa.txt`. Entre la etiqueta y la corrida: no tocar src/ ni data/, no correr el motor ni el caso.
- Siguiente: `python -m laboratorio.backtest multidivisa` UNA vez → reports/prueba_multidivisa.md, HECHO.json; después, el comando de sellos (sección 7) y parada.
- PR aparte pendiente (#8): hash de datos de fichas sin depender del fin de línea. README en inglés: PR #7. Al fusionar, sumar conteos de pruebas del README.
- Regla vigente: ninguna salida previa a la corrida da valores de las divisas nuevas con fecha ≥ 2020-01-01; solo conteos.
- Portafolio: ficha de Vektor FX en PR #5 y #7 de JohanGB.github.io, sin fusionar.
- Prueba final (16-nov): única confirmatoria con ÉXITO = `lightgbm_cuantiles` a h = 1 (CRPS/base 0,977). Caso compra de dólares: corrida vigente 6506dbba3261.
- Pendiente de M7: aviso del README con la frase exacta de la regla 3. F6 sin corregir: I2, I5/I6, I9 y menores.
- Git: `* -text` salvo `*.py` y `docs/prerregistro*.md` (`eol=lf`). data/processed y runs/**/*.csv.gz ignorados. Repo PÚBLICO. Licencias MIT (código) y CC BY 4.0 (docs, reports, runs, respaldo, supuestos).
