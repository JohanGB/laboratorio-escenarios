# Estado
Vektor FX (fases M0-M7, docs/prompts/PROMPT_VEKTOR_FX.md). M0, M1 y M2 cerrados y fusionados (PR #1-#5). Cada fase: rama + PR, CI en verde, merge sin squash. Decisiones en docs/decisiones.md.
- **M3 (8-dic): BORRADOR del prerregistro** en `docs/prerregistro_multidivisa_borrador.md` (rama `m3-prerregistro-borrador`). PARADA OBLIGATORIA: esperando las respuestas del autor a sus 11 preguntas (sección 11). Ya hecho, sin depender de ellas: `backtest/datos_divisas.cargar_desarrollo_divisa` con prueba de fuga (corta < 2020 al leer). Sin su «sí»: no se escribe `backtest/final_divisas.py` definitivo, no hay hashes ni etiqueta, no se abre ningún dato de las divisas nuevas ≥ 2020.
- Lecturas por defecto del borrador: serie X/COP; historia completa con bandas (como la prueba final); mismas 14 variables de LightGBM; familia de 6 pruebas a h = 1 con Holm aparte; 5-63 días solo descriptivos; canasta 1/3 USD-EUR-MXN a 21 y 63 (filtrada principal, `bootstrap_est` sensibilidad, más `bloque="mediana"`); sellos semanales, evaluación a 63 días con ≥ 40 sellos.
- Tras el «sí»: desarrollo de las 6 divisas (< 2020) con prueba de fuga, extraer el candado común de `backtest/final.py` sin cambiar su comportamiento, scikit-learn en el hash de entorno, cerrar y etiquetar `prerregistro-multidivisa`.
- M2: `motor/conjunto.simular_conjunto` (factores TRM y USD por X, índices de bloque compartidos, triangulación exacta, muestra común desde que todas flotan: con CNY 2005-07-23). Supuesto CCC aceptado para la variante filtrada. Reporte reports/m2_conjunto.md.
- PR aparte pendiente: normalizar CRLF→LF en `motor/ficha.hash_archivo` (solo fichas nuevas; NO tocar `backtest/ejecucion.hash_archivo`).
- Regla vigente: ninguna salida de M1-M3 da valores de las divisas nuevas con fecha ≥ 2020-01-01; solo conteos.
- Portafolio: ficha fija en «más de 400 pruebas en CI» (PR #7 de JohanGB.github.io, sin fusionar).
- Prueba final (16-nov): única confirmatoria con ÉXITO = `lightgbm_cuantiles` a h = 1 (CRPS/base 0,977). Caso compra de dólares: corrida vigente 6506dbba3261.
- Pendiente de M7: el aviso del README no usa aún la frase exacta de la regla 3. F6 sin corregir: I2, I5/I6, I9 y menores.
- Git: `* -text` salvo `*.py` y `docs/prerregistro*.md` (`eol=lf`). data/processed y runs/**/*.csv.gz ignorados. Repo PÚBLICO. Licencias MIT (código) y CC BY 4.0 (docs, reports, runs, respaldo, supuestos).
