# Estado
Vektor FX (fases M0-M7, docs/prompts/PROMPT_VEKTOR_FX.md). M0, M1 y M2 cerrados y fusionados (PR #1-#5). Cada fase: rama + PR, CI en verde, merge sin squash. Decisiones en docs/decisiones.md.
- **M3 (8/9-dic)**: autor dijo «sí» a las 11 preguntas. Prerregistro CERRADO en `docs/prerregistro_multidivisa.md`, etiqueta `prerregistro-multidivisa` (rama `m3-prerregistro-borrador`, PR #6). Desarrollo < 2020 en reports/m3_desarrollo.md (LightGBM mejor a h=1 en 6/6, evidencia en 5; EUR p = 0,059).
- Código: `backtest/multidivisa.py` (constantes), `final_divisas.py` (corrida única con el candado de `final.py` parametrizado, scikit-learn en el hash de entorno, canasta), `datos_divisas.py`, `reportes/prueba_multidivisa.py` y `m3_desarrollo.py`. Pruebas del candado solo con datos sintéticos.
- Entorno de la corrida: nube de la sesión (Linux, Python 3.13.18), `requirements-prueba-multidivisa.txt`. Entre la etiqueta y la corrida: no tocar src/ ni data/, no correr el motor ni el caso.
- **Corrida única hecha (9-dic, 00:10-00:42, sin reanudaciones)**: reports/prueba_multidivisa.md. Confirmadas 5/6 (EUR, JPY, CNY, CHF, BRL; CRPS/base 0,979-0,991); MXN no confirmada. Canasta compatible con 0,95 en las tres variantes. Los csv.gz no están en git (como en la prueba final): paquete entregado al autor; SHA-256 en HECHO.json.
- **Sellos (15-dic)**: `python -m laboratorio.pronostico sellar|evaluar`; datos al día en `data/al_dia/` (fuera de git; FRED y TRM verificados por SHA-256 contra la descarga oficial). Primer sello `pronosticos/2026-12-15.json` (martes, con motivo escrito). Siguiente sello: lunes 21-dic. Primera prueba formal: 63 días con ≥ 40 sellos. Etiqueta `prerregistro-multidivisa` ya en GitHub.
- PR #8 (hash de fichas) y #7 (README en inglés) abiertos. Al fusionar, recalcular el conteo de pruebas del README.
- Regla vigente: ninguna salida previa a la corrida da valores de las divisas nuevas con fecha ≥ 2020-01-01; solo conteos.
- Portafolio: rediseño + ficha de Vektor FX en el PR #8 de JohanGB.github.io (incluye #5 y #7).
- Prueba final (16-nov): única confirmatoria con ÉXITO = `lightgbm_cuantiles` a h = 1 (CRPS/base 0,977). Caso compra de dólares: corrida vigente 6506dbba3261.
- Pendiente de M7: aviso del README con la frase exacta de la regla 3. F6 sin corregir: I2, I5/I6, I9 y menores.
- Git: `* -text` salvo `*.py` y `docs/prerregistro*.md` (`eol=lf`). data/processed y runs/**/*.csv.gz ignorados. Repo PÚBLICO. Licencias MIT (código) y CC BY 4.0 (docs, reports, runs, respaldo, supuestos).
