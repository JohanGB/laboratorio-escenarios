# Decisiones

Formato: fecha · decisión · alternativa descartada · motivo. Las decisiones previas a F1 siguen en
`docs/estado.md` y en los docstrings; se trasladan aquí en A1 (paso 3).

## 15-nov-2026 · F1 (cimientos)

- **Git sin conversión de fin de línea** (`core.autocrlf=false`, `.gitattributes: * -text`).
  Descartado: el valor por defecto de Windows. Motivo: cambiaría bytes al clonar y rompería los
  SHA-256 de `data/raw/` y el hash de código de las fichas.
- **`data/raw/` se versiona** (4,0 MB < 10 MB). `.playwright-mcp/` se ignora; borrarlo queda para A1.
- **Autor git genérico «analista»**, configurado solo en este repositorio. Motivo: privacidad.
- **N5, sin cambios en el código.** Cifras (desarrollo, 1991-12-02 a 2019-12-31):
  `dolar30` es NaN hasta el 2006-02-08 (la serie empieza el 2006-01-02, más 8 días de rezago y
  30 de ventana): 263 orígenes de 2005-2006 y 3216 filas de entrenamiento de 1992-2006. `pol90`
  es NaN hasta el 1998-05-14: 0 orígenes y 1344 filas de entrenamiento. `brent30`, `fed` y
  `fed90` no tienen NaN. La regresión por cuantiles no usa `dolar30`, `pol` ni `pol90`.
  LightGBM las usa con NaN nativo (aprende una rama por defecto para el faltante). El NaN de la
  fila t depende solo de si el dato ya estaba publicado en t, así que no hay información futura.
  Riesgo que queda: «falta el dato» se vuelve una señal de época (antes o después de 2006); es
  causal, pero puede confundirse con el régimen. Canario nuevo:
  `test_lightgbm_sin_fuga_con_series_externas_que_empiezan_tarde`.
- **R1: corrida larga aparte** (`FABRICAS_LARGOS`, `--largo`, `runs/backtest_largo/`, embargo de
  252: 3304 orígenes hasta el 2018-12-11). La corrida corta conserva sus 3493 orígenes (hay
  prueba). Entran caminata, simulaciones históricas, EWMA, GARCH/GJR/EGARCH y los dos bootstrap.
  Descartados: regresión por cuantiles y LightGBM, porque a 252 días entrenarían con ≈ n/252
  objetivos independientes, muy traslapados. Correrla queda para O3.
- **R4: `NIVELES_COLA`** con ambas colas (0,0025…0,025 y sus espejos). Descartado: solo la cola
  inferior. Motivo: la cola superior es el alza del dólar, ya subcubierta a h=1.
- **Bootstrap estacionario, dos variantes**:
  - *Simple*: rendimientos de toda la historia, banda incluida. Descartado: solo desde la
    flotación (1999-09-25). Motivo: conserva 1997-1999 como evento extremo y es coherente con
    «la banda no se excluye».
  - *Filtrado*: residuos z = r/σ_EWMA de toda la historia, reescalados con una volatilidad que
    parte de la del origen y vuelve a la de largo plazo con persistencia ρ estimada a 21 pasos
    (≈ 0,984 en 2018). Descartados: σ del origen constante hasta 252 días (sobreestima tras un
    choque) y una recursión GARCH aleatoria (duplicaría la agrupación de volatilidad que ya
    traen los bloques y es terreno de O1/FHS).
- **Longitud de bloque = máx(PW sobre la serie, PW sobre |serie|)**. Descartado: PW solo sobre
  la serie. Motivo: los rendimientos casi no tienen autocorrelación lineal (bloque ≈ 6-8) pero
  su volatilidad sí (|r|: 93-180). Con bloques de 7 días, la agrupación de volatilidad se pierde
  y las colas a 126-252 días salen estrechas. Tope: min(3√n, n/3).
- **Remuestreo circular** (Politis-Romano): un horizonte mayor que la historia disponible no falla.
- **Estos modelos nacen de mirar el desarrollo** (los hallazgos de la fase 2: cola superior
  subcubierta, IGARCH). Cuentan como búsqueda: el MCS (F2) y la corrección de Holm deben
  comparar el conjunto completo de candidatos, incluidos los dos bootstrap, no solo el ganador.

## 15-nov-2026 · O1 (GARCH estable y cola superior)
- **Arranque en caliente con respaldo en frío.** Se parte de los parámetros del reajuste anterior;
  si falla, se reintenta con los valores iniciales de `arch`. Descartado: solo caliente (un mal
  óptimo previo se arrastraría). La escala ×100 ya existía y no se tocó.
- **Causa real de los fallos: tolerancia, no convergencia.** El arranque en frío reproduce los 38
  fallos de GARCH y 28 de GJR de la fase 2; todos los de GARCH eran `explosivo`: SLSQP converge a
  la frontera IGARCH con holgura ≈ 1e-5 (p. ej. α+β = 1,00001) y el código rechazaba > 1 + 1e-6.
  Decisión: tolerancia 1e-4 (`TOL_PERSISTENCIA`). Descartados: proyectar a α+β = 1 exacto
  (cambia parámetros que el optimizador sí eligió) y dejarlo como fallo (conserva parámetros
  viejos que también son IGARCH). Efecto: varianza a 252 pasos a lo sumo +2,5 %. Resultado
  (167 reajustes): GARCH 38 → 0, GJR 28 → 1, GJR-skewt 32 → 1, EGARCH 0 → 0 (los que quedan son
  `no_convergio`). El caliente solo, sin la tolerancia, apenas baja a 36 y 25. Persistencia = 1
  en todos los reajustes de GARCH/GJR: son IGARCH en la práctica, con α ≈ 0,18-0,20 (EWMA: 0,06).
  Cifras en reports/o1_convergencia.md. Los CSV de garch_t/gjr_t/egarch_t de la fase 2 quedan obsoletos:
  O3 debe correrlos con `--forzar`.
- **t asimétrica (`skewt` de Hansen, la de `arch`) para GJR y EGARCH.** Simulación por inversión
  de la CDF (`ppf`) con generador por origen. Persistencia del GJR-skewt reportada como α+γ/2+β
  (exacta solo con innovaciones simétricas; es un indicador).
- **FHS con dos filtros** (EWMA 0,94 y GJR-t), residuos empíricos de toda la historia (banda
  incluida, coherente con el bootstrap), sin renormalizar a varianza 1 (FHS clásica). h = 1
  exacto (σ·cuantil empírico); h > 1 trayectorias con la recursión del filtro. Descartado:
  ventana de residuos (otro hiperparámetro elegido mirando el desarrollo).
- **Búsqueda.** gjr_skewt, egarch_skewt, fhs_ewma y fhs_gjr nacen de mirar el desarrollo (cola
  superior subcubierta, IGARCH): el MCS de F2 los compara junto con todo el catálogo.

## 15-nov-2026 · O2 (Markov)
- **MarkovRegression de statsmodels, 2 y 3 estados de varianza, normal, media cero, r·100.**
  Filtro de Hamilton propio (igual a statsmodels, hay prueba) para pronosticar con parámetros
  fijos y verificar la causalidad. Estados ordenados por varianza en cada reajuste.
- **`maxiter=500`** (statsmodels trae 50): con 3 estados y 600 datos sintéticos no convergía con 50.
- **Reajuste:** 2 estados cada 21 (≈ 0,5-1,4 s por estimación); 3 estados cada 63 (7-15 s), por
  la regla de los 2 s de B2.
- **h = 1 exacto** (cuantiles de la mezcla de normales por bisección); h > 1 trayectorias de
  estado. Descartado: mezcla con las probabilidades proyectadas a h pasos (ignora que la varianza
  acumulada depende de la trayectoria).
- **Diagnóstico** (reports/o2_markov.md): el estado alto domina en 2008 y 2014-2015; con 2 estados
  separa sobre todo banda vs. flotación. Ambas variantes van al backtest; decide el MCS.

## 15-nov-2026 · F2 (pruebas que faltan)
- **ES desde la corrida (decisión A, confirmada por el autor).** El corredor pide en UNA llamada
  `NIVELES` + `NIVELES_COLA` + una rejilla de 25 puntos medios por cola (α = 0,025) y guarda
  `runs/backtest_desarrollo/cola/<modelo>.csv.gz` (c_<nivel>, es_inf, es_sup). Mismas
  simulaciones: la tabla principal y el CRPS no cambian (hay prueba). Error de la rejilla frente
  a la normal exacta < 0,5 %. Regresión por cuantiles y LightGBM: ES «no aplica» (un modelo por
  nivel, entrenados solo para los 11 niveles). Sin cola en la corrida larga.
- **Z2 de Acerbi-Székely solo a h = 1**, contra los umbrales del artículo (−0,70 al 5 %); sin
  p-valor exacto porque no se guardan las simulaciones.
- **Uniformidad del PIT: ji-cuadrado por casillas (decisión B; el autor delegó la elección).**
  Descartada: Kolmogorov-Smirnov sobre el PIT interpolado. Motivo: con 11 cuantiles el PIT no
  se conoce por debajo de 1 % ni por encima de 99 %, y KS dependería de cómo se rellenen las
  colas, que es justo lo que interesa. La ji-cuadrado es exacta a h = 1; a h > 1 usa n/h, fusiona
  casillas con < 5 esperadas y se marca «aproximada». El PIT interpolado queda para figuras.
- **MCS**: `arch.bootstrap.MCS`, α = 0,10, estadístico de rango, bootstrap estacionario, 5000
  réplicas, bloque máx(2h, 10), semilla fija, orígenes comunes. Compara todo el catálogo, líneas
  base incluidas. Columnas idénticas se calculan una vez (arch falla con varianza cero).
- **Acierto direccional solo a h = 1** (binomial y Pesaran-Timmermann), con la mediana como
  pronóstico; ceros descartados. En modelos de media cero que simulan, la mediana es ruido.
- **Horizontes largos**: cobertura 90 % y 95 % con Clopper-Pearson y n/h; descriptivo, sin MCS.
- **Alcance (decisión C)**: el reporte de fase 2 ya incluye las secciones nuevas (probado con
  datos sintéticos). O3 solo corre. El caché exige la tabla de cola: los modelos que pueden
  darla se vuelven a correr solos; aun así O3 debe usar `--forzar` por el cambio de O1.

## 15-nov-2026 · O3 (backtest completo)
- **Muestreo exacto de la t asimétrica** (dos lados de Hansen: |t| escalado por 1−λ o 1+λ) en
  lugar de invertir la CDF con `arch.SkewStudent.ppf`. Motivo: la inversión costaba ≈ 0,19 s por
  origen (≈ 40 min en la corrida larga, sobre el límite de 15); subir el paso de reajuste no
  servía porque el costo era simular. Misma distribución (prueba contra la ppf de `arch`).
  Ningún resultado previo usaba la versión vieja.
- **Ningún paso de reajuste cambió**: ningún modelo pasó de 15 min (máximo reg_cuantiles 10,6 min
  en la corta; markov_3 6,3 min en la larga). Corta y larga en paralelo (2 procesos, 4 núcleos):
  34 y 40 min. RAM: ≤ 190 MB por proceso, mínimo libre 0,58 GB de 8 (runs/o3_ram.log).
- El protocolo del reporte arma los pasos de reajuste desde los metadatos de cada corrida.

## 16-nov-2026 · F3 (conclusiones)
- **Regla del veredicto (N2).** Principal: MCS por horizonte; un horizonte tiene modelo útil solo
  si ninguna línea base queda en su MCS. Verificación: Diebold-Mariano contra la mejor línea base
  con Holm entre los horizontes de cada modelo (< 0,05). Descartado: usar el criterio por pares
  del resumen para concluir (premia al ganador de muchas pruebas). El criterio de descarte
  original no se tocó: el resumen lo sigue mostrando. Resultado: solo `lightgbm_cuantiles` a
  h = 1; `reg_cuantiles` (p_mcs = 0,063) es casi-acierto y no se rescata.
- **N4, LightGBM a 21 y 63.** Diagnóstico con el mismo esquema sin variables (aísla la
  estandarización) y la pérdida dentro/fuera de muestra: a 21 es sobreajuste; a 63, sobreajuste
  más estandarización (reports/f3_lightgbm.md). No se retoca el modelo: sería buscar en desarrollo.
- **Conclusiones en archivo aparte** (`reports/fase2_conclusiones.md`, con el hash de datos en la
  primera línea). El reporte las incluye solo si ese hash coincide con el de las corridas; si
  no, avisa que están obsoletas. Descartado: escribirlas dentro del código del reporte (quedarían
  pegadas a cifras viejas sin aviso).
- **Motor del caso: `bootstrap_est_filtrado` en todos sus horizontes**; el bootstrap simple queda
  como sensibilidad (a h = 1 se rechazan su VaR y su ES). Motivo: da trayectorias, está en el MCS
  a 5-63 y es el de cobertura más cercana a la nominal; no porque gane en CRPS. Pendiente de
  que el autor lo confirme en las preguntas del prerregistro (F4).
- **Fichas**: `lightgbm_cuantiles` (único que sobrevive) y `bootstrap_est_filtrado`. La segunda
  no sobrevive: se escribe porque es el motor del caso y sus límites deben quedar a la vista.

## 16-nov-2026 · F4 (prerregistro y código de la prueba final)
- **Candado en el cargador (R3).** `cargar_prueba_final` es la única función que entrega datos
  ≥ 2020 y antes verifica contra `docs/prerregistro.md` los hashes de `src/**/*.py`, de los tres
  CSV que usan los modelos y del entorno (versiones de Python y bibliotecas numéricas).
  Descartado: verificar solo en el comando (cualquier script podría saltárselo) y solo `trm.csv`
  (LightGBM y la regresión usan las series externas).
- **Corrida única**: `runs/prueba_final/HECHO.json` impide repetir; no existe `--forzar`. Una
  corrida interrumpida se reanuda (los modelos son deterministas).
- **Familia confirmatoria: una prueba por horizonte** (campeón del MCS de desarrollo contra la
  línea base de desarrollo; LightGBM a 1, EWMA a 5/21/63), DM unilateral con Holm entre las
  cuatro. Descartados: (a) solo h = 1 (deja tres horizontes sin criterio de éxito, que F4 pide);
  (b) exigir además estar en el MCS de la prueba final (con ≈ 27 ventanas a h = 63 casi nunca
  excluye a nadie; el MCS queda como descriptivo). Costo asumido: Holm multiplica por 4 el p de h = 1.
- **El motor del caso no se cambia a la vista de la prueba**: se publica su cobertura con n
  efectivo y, si 0,95 queda fuera del intervalo, el caso lo dice. Descartado: «si falla, otro
  motor» (sería elegir con la prueba final).
- **Lista cerrada = los 17 + 15 del catálogo**: todos cumplen la regla de C1.
- **Borrador, no prerregistro**: el texto vive en `docs/prerregistro_borrador.md` hasta que el autor
  responda las preguntas; con ese nombre el comando no corre. Al cerrar: renombrar, pegar la
  salida de `final --hashes` y commit `prerregistro prueba final`.
- `backtest/ejecucion.py`: la ejecución de un modelo salió de `__main__` para que desarrollo y
  prueba final usen el mismo código. El reporte final no incluye veredicto ni conclusiones libres.

## 16-nov-2026 · F4 (candados antes de cerrar el prerregistro)
- **Git como testigo del prerregistro.** `verificar_prerregistro` exige la etiqueta
  `prerregistro-final`, que `docs/prerregistro.md`, `src/` y `data/` sean iguales a ese commit y
  que `src/` y `data/` no tengan archivos sin versionar. Descartado: solo hashes (el prerregistro
  se podía editar junto con sus hashes sin dejar fecha).
- **Adenda = etiqueta nueva** `prerregistro-adenda-1`, `-2`… en un commit posterior; vale la
  última y `prerregistro-final` no se mueve ni se borra (decisión del autor al responder la
  pregunta 8). Descartado: mover la etiqueta original. El código exige numeración sin saltos y
  orden en la historia; con la prueba abierta, INICIADA.json detecta si la original se movió.
- **El caché de la prueba final solo vale con los mismos hashes** (código, entorno y datos) en el
  .json; si no, el modelo se repite. Descartado: fiarse de que existan los archivos.
- **INICIADA.json antes de leer datos** (hora, hashes, commits; las reanudaciones se agregan) y
  **HECHO.json con el SHA-256 de cada resultado**. La corrida no imprime cifras (ni segundos ni
  fallos): solo nombre y estado de cada modelo.
- **Fin de línea**: `*.py` y `docs/prerregistro*.md` con `eol=lf`; el resto sigue en `-text`
  (47 archivos versionados en CRLF y `data/raw/` cuyos bytes ya citan otros hashes). `hash_codigo`
  normaliza CRLF a LF. Descartado: `eol=lf` para todo.
- **El reporte final agrega** la advertencia de cobertura permanente a 63/126/252 con n efectivo,
  la línea de sensibilidad de h = 1 sin covid ni 2022 (descriptiva) y la nota de respaldo
  indirecto al caso (230 días, costo total). Va en el código porque este se congela al etiquetar.
- **Lectores sin candado** (grep de `src/`): la ruta de la prueba final solo lee los tres CSV del
  candado; `reportes/fase0.py` y `motor/datos.py` leen `trm.csv` completo y el motor agrega líneas
  a `data/supuestos/registro.jsonl` (correr el caso tras etiquetar bloquea la prueba). Declarado.

## 16-nov-2026 · F4 (cierre del prerregistro)
- **Prerregistro cerrado**: el autor respondió sí a las 8 preguntas (la 8 con la condición de las
  adendas como etiquetas nuevas). `docs/prerregistro_borrador.md` pasó a `docs/prerregistro.md`,
  commit `prerregistro prueba final`, etiqueta `prerregistro-final`. Desde aquí `src/`, `data/` y
  el prerregistro no se tocan hasta después de la corrida. La prueba final NO se ha corrido.

## 16-nov-2026 · F5 (Monte Carlo en el caso)
- **El motor del caso es el modelo evaluado, sin reescribir.** `motor/montecarlo.py` instancia
  `BootstrapEstacionario`, usa su `ajustar` y `trayectorias` y el mismo generador por origen; una
  prueba exige cuantiles idénticos a `pronosticar`. F5 no toca `modelos/`, `backtest/` ni
  `evaluacion/`. Descartado: un bootstrap propio del caso (no tendría evaluación).
- **Toda la historia, no solo flotación** (D1 pedía flotación). Motivo: es la muestra del modelo
  evaluado; con otra, las coberturas medidas no respaldarían las cifras. Costo declarado en el
  reporte: la deriva histórica entra en las trayectorias (mediana a 252 días por encima de hoy) y
  en el motor filtrado pesa más que en el simple. No se corrige: el motor quedó prerregistrado.
- **Meses → pasos desde los datos** (`historica.pasos_por_compra`: mediana de observaciones por
  ventana). La serie trae ≈ 20 observaciones por mes: la última compra cae a 217 días con TRM, no
  a los «unos 230» del prerregistro. Descartado: 21 pasos por mes (alargaría el horizonte ≈ 5 %).
- **Sin variante con modelos** (decisión del autor): `lightgbm_cuantiles` solo se cita a h = 1
  (CRPS/base y su cola superior subcubierta); el caso no calcula su banda ni lo usa para simular.
- **Respaldo como dato con hash**: `data/respaldo/prueba_final.json` (`python -m laboratorio.motor
  respaldo`) resume la prueba final con `cobertura_motor`, `confirmar` y `pruebas_var`; entra en
  el hash de datos del caso. Sin archivo, todo dice «sin respaldo fuera de muestra».
  Descartado: leer `runs/**/*.csv.gz` en cada corrida (no están versionados).
- **Qué respalda qué**: la banda del 95 % de la TRM a 1/5/21/63/126/252 cita su cobertura medida
  y n efectivo (advertencia siempre a 63/126/252); el costo total y sus probabilidades quedan
  «sin respaldo fuera de muestra» con la frase de respaldo indirecto del prerregistro.
- **Semilla y trayectorias en la ficha**, no en el registro de supuestos (que no cambia).
- **Hash de la prueba final.** F5 modifica `src/`, así que el `hash_codigo` actual ya no coincide
  con el del prerregistro ni con el de los resultados. El de la prueba final se reproduce con
  `git checkout prerregistro-adenda-1` (y `python -m laboratorio.backtest final --hashes`); la
  prueba no se puede repetir (HECHO.json) y `final --verificar` fallará desde este commit: es lo esperado.

## 16-nov-2026 · F5b (análisis posterior: solo flotación)
- **Sensibilidad «análisis posterior (no confirmatorio)» al lado del motor**, que sigue siendo el
  principal. `montecarlo.simular(..., desde=)` remuestrea solo las observaciones desde
  `historica.desde` (1999-09-25); misma semilla (20240501) y mismas 10.000 trayectorias. No toca
  `modelos/`, `backtest/`, `evaluacion/` ni `reportes/`.
- **Solo cambia la muestra.** Bloque, σ̄, ρ y σ del origen son los del motor ajustado con toda la
  historia. Con 10.000 trayectorias: mediana de la TRM a 252 días +2,3 % (motor +9,2 %) y
  P(superar presupuesto) **31,5 %** (motor 45,4 %). Descartada: reajustar además bloque, σ̄ y ρ
  solo con la flotación, que da +2,5 % y **32,8 %**. Motivo de implementar una sola: la primera
  aísla una causa (la muestra) y la segunda mezcla dos (muestra y escala de volatilidad); la
  diferencia entre ambas (1,3 puntos) es pequeña frente a los 14 puntos que las separan del
  motor, y publicar dos variantes daría a elegir entre cifras, ninguna evaluada. La de 32,8 % se
  calculó en memoria y no queda en el código ni en el reporte.
- **Causa verificada con `data/processed/trm.csv`** (la hipótesis del autor se confirma): la banda
  es el 23,0 % de los rendimientos, con deriva de 14,5 % por año y volatilidad diaria de 0,413 %;
  la flotación, 1,9 % por año y 0,733 %. El choque estandarizado medio z = r/σ vale 0,179 en la
  banda y 0,016 en la flotación: la banda pone 0,041 de los 0,053 del conjunto. Reescalados con la
  volatilidad de largo plazo, los choques de la banda equivalen a 0,121 % diario, 2,1 veces su
  depreciación real (0,059 %). Las cifras van al reporte con hash (`causa.*`).
- **Las cifras del motor no cambian**: las 137 claves de la corrida versionada 200b84c2c1a1 dan lo
  mismo con el código nuevo (comprobado en memoria con 10.000 trayectorias). Corrida nueva =
  ficha nueva (cambian el hash de código y el de datos).

## 16-nov-2026 · F6 (revisión externa)
- **Bloqueante B1, corregido.** La sección 4 del caso decía que el filtrado impide que la banda se
  traslade a hoy. Vale para la volatilidad; la deriva de la banda entra amplificada y mueve la
  cifra principal de ≈ 31 % a 45 %. El texto ahora lo dice y remite al análisis posterior.
- **Bloqueante B2, corregido.** En la sección 5 la mediana aparecía en la misma fila que la
  cobertura medida, como si esta la respaldara. La cobertura respalda los límites; cada fila dice
  ahora «límites: prueba final…; Mediana: sin respaldo fuera de muestra».
- **I1 publicado como análisis posterior (decisión del autor).** `motor/respaldo.asimetria_motor`
  cuenta, con los resultados de la prueba final, la proporción de veces que la TRM real quedó
  bajo la mediana del motor y fuera de cada límite, con el n efectivo y el intervalo binomial de
  `cobertura_n_efectivo`. Resultado: bajo la mediana 0,542/0,568/0,620/0,663/0,710/0,801 a
  1/5/21/63/126/252; a 252 días, 6,8 % bajo el límite inferior y 0,0 % sobre el superior. A 63,
  126 y 252 días el reporte lo llama indicio, no prueba. `data/respaldo/prueba_final.json` se
  regeneró: ningún valor anterior cambió (comprobado) y se agregó la sección `posterior`;
  cambia su SHA-256 y, con él, el hash de datos del caso. Descartado: escribirlo en
  `reportes/prueba_final.py` (ese reporte es solo lo prerregistrado).
- **I3 corregido**: la ficha de `bootstrap_est_filtrado` decía «falta la prueba final» y «no tiene
  opinión de dirección»; ahora trae las cifras de la prueba final, la deriva implícita y su causa.
- **I4 corregido**: «Error de Monte Carlo… a lo sumo ±» era un error estándar; el reporte lo llama
  así y aclara que no es una cota.
- **Frase inicial del reporte** (pedido del autor): las tres P(superar presupuesto), de menor a
  mayor, y que la diferencia viene sobre todo de la deriva que cada método supone.
- **Sin fugas halladas y coberturas reales**: los 82 SHA-256 de `HECHO.json` coinciden con los
  archivos locales, las 12 coberturas del respaldo se recomputan idénticas desde
  `runs/prueba_final*/` y `trm.csv` es el de la prueba final. Lo importante y lo menor que no se
  corrigió queda listado en `docs/estado.md`.

## 17-nov-2026 · M0 (higiene del repositorio, Vektor FX)
- **Prompt que manda**: `docs/prompts/PROMPT_VEKTOR_FX.md`. Los cuatro prompts anteriores se
  movieron con `git mv` a `docs/prompts/` sin editarlos (se citan entre sí por nombre, y siguen
  juntos). `CLAUDE.md` apunta a las rutas nuevas (hay prueba de que existen).
- **a. Instalación**: `pyproject.toml` con `[build-system]` (setuptools ≥ 61), `numpy` explícito,
  extra `dev = [pytest, hypothesis]` y paquetes bajo `src/`. `*.egg-info/` y `build/` ignorados.
  Ningún `.py` de `src/` cambió: `hash_codigo` no se mueve por M0.
- **b. Número de pruebas**: 372 (365 + 7 de `tests/test_higiene.py`). `test_readme_cita_el_numero_real_de_pruebas`
  compara el README con `pytest --collect-only -q`; cada fase que agregue pruebas debe
  actualizar el README o esa prueba falla (es lo buscado).
- **c. Entorno**: `requirements-prueba-final.txt` con las seis versiones de la §10 del
  prerregistro (Python 3.11.9 en comentario: pip no lo instala). Hay prueba de que coincide con
  la línea «Entorno:» del prerregistro. El README lo cita en «Reproducir la prueba final».
- **e. `runs/*.log` se quedan donde están.** `docs/decisiones.md` cita `runs/o3_ram.log`;
  moverlos rompería esa referencia sin ganar nada, y `runs/` no se ve en la portada. No se borran.
- **g. Datos de las pruebas (I7 cerrado)**: `tests/conftest.py` reconstruye `data/processed` al
  iniciar la sesión si falta cualquiera de sus 7 archivos, y detiene la sesión con un mensaje
  claro (código 4) si no hay `data/raw`. Se quitaron los saltos por falta de datos de seis
  módulos (los cinco de I7 y `test_datos.py`); hay prueba de que no vuelven. **Desviación del
  prompt**: este pide `python -m laboratorio.datos`, pero ese comando solo escribe
  `manifest.json` y `validacion.json`; `data/processed` lo genera `python -m
  laboratorio.datos.limpieza` (`limpiar`). Se usa esa función. Comprobado: borrando
  `data/processed`, la reconstrucción da los 7 archivos idénticos byte a byte.
- **h. Integración continua**: `.github/workflows/pruebas.yml` (Ubuntu, Python 3.11). Lectura
  conservadora: instala `.[dev]` **con `requirements-prueba-final.txt` como restricción**, para
  que las pruebas numéricas no cambien por versiones nuevas de las bibliotecas. Marcadas
  `lento` (> 30 s en la corrida local de 17-nov): `test_cuantiles::test_qr_con_variables…`
  (165 s) y `test_markov::test_calibrado_en_su_proceso_generador` (35 s). La verificación de
  hashes de la prueba final no entra en CI.
- **f. Licencia**: pendiente de la respuesta del autor; no se creó `LICENSE`.

## 17-nov-2026 · M0, ajustes del autor (nombre, licencia, flujo de ramas)
- **Nombre público: «Vektor FX»** (decisión del autor; ya era el de la ficha del portafolio), con
  título «Vektor FX — Laboratorio de Escenarios» (se aplica al README en M7) y repositorio
  sugerido `vektor-fx`. El paquete sigue siendo `laboratorio`. Prompt renombrado con `git mv` a
  `docs/prompts/PROMPT_VEKTOR_FX.md`. Se reemplazó el nombre anterior en `CLAUDE.md`,
  `docs/decisiones.md`, `docs/estado.md` y el prompt. Ningún archivo intocable lo mencionaba
  (`docs/prerregistro.md`, etiquetas, `runs/`): comprobado con `git grep` de las variantes con y
  sin tilde. `hash_codigo` sin cambios (cfb1ad53…, ningún `.py` de `src/` tocado).
- **Prompt, M1 paso 6**: el comando que genera `data/processed` es
  `python -m laboratorio.datos.limpieza` (desviación 4 de M0, aceptada por el autor).
- **Licencias**: `LICENSE` (MIT, Johan Esteban García Bautista, 2026) para código, pruebas y
  configuración; `LICENSE-docs` (CC BY 4.0, texto oficial de creativecommons.org sin cambios)
  para `reports/` y `docs/`. `data/raw/` conserva los términos de sus fuentes; el README lo dice y
  extiende lo mismo a `data/processed/` (derivado de raw). Sin decidir: `runs/`, `data/respaldo/`
  y `data/supuestos/` (salidas y supuestos; no están en ninguna de las dos listas del autor).
- **Flujo**: desde M0 cada fase va en su rama (`m0-higiene`, `m1-datos`, `m2-motor`…) con PR a
  `main`; se fusiona con merge commit (sin squash) solo con la CI en verde.
- **Primera CI en rojo (PR #1)**: `test_backtest_infra::test_todo_modelo_del_catalogo…` falló con
  `LightGBMError: scikit-learn is required for lightgbm.sklearn`. Dependencia no declarada desde
  siempre (local estaba instalada). Se declara `scikit-learn` en `pyproject.toml` y se fija
  `scikit-learn==1.8.0` en `requirements-prueba-final.txt`, la del equipo de la prueba final
  (instalada el 26-ene-2026). No figura en el prerregistro ni en `hash_entorno`; se anota en el
  archivo. Ninguna restricción se relajó.

## 17-nov-2026 · Cierre de M0: licencias de resultados y scikit-learn fuera del hash de entorno
- **Licencias (decisión del autor)**: `runs/`, `data/respaldo/` y `data/supuestos/` quedan bajo
  CC BY 4.0, como los reportes (son resultados y supuestos del proyecto, no código). El README
  aclara que `runs/` y `data/respaldo/` derivan de datos públicos cuyas fuentes conservan sus
  términos.
- **scikit-learn en la prueba final**: la prueba final (16-nov-2026) se corrió con
  scikit-learn 1.8.0 (instalada el 26-ene-2026), que `lightgbm.LGBMRegressor` usa por debajo.
  Esa versión **no quedó dentro de `hash_entorno`**: `PAQUETES` de `backtest/final.py` no la
  incluye. No se cambia `PAQUETES`: tocar `src/` cambiaría `hash_codigo` y el prerregistro está
  cerrado. El registro de esa versión es `requirements-prueba-final.txt` (agregado después de la
  prueba, el 17-nov-2026; no es un hash prerregistrado).
- **Para M3**: el prerregistro multidivisa debe incluir `scikit-learn` en la lista de paquetes de
  su hash de entorno.

## 17-nov-2026 · M1 (datos multidivisa)
- **Series FRED vigentes**: las seis páginas decían «Updated: Nov 16, 2026» y último dato el
  2026-11-13; ninguna descontinuada. `curl` a la página de la serie fue rechazado por FRED; la
  comprobación se hizo con un lector web y la descarga con `fredgraph.csv` (como las series FRED
  existentes). Archivos nuevos en `data/raw/` con el patrón `<divisa>_fred_<id>_20261117.csv` y
  filas nuevas al final de `data/raw/MANIFEST.csv` (filas = líneas de datos, incluidas las vacías).
  Ningún archivo existente de `data/raw/` cambió.
- **Prueba final intacta**: con los archivos nuevos, `limpiar` produce `trm.csv`,
  `externas_diario.csv`, `tasas_diarias.csv`, `dtf.csv`, `ipc_mensual.csv` y `uvr_diaria.csv`
  idénticos byte a byte (comprobado con `cmp`): los hashes de datos de la prueba final no
  cambian. `construir_externas` elige archivos por prefijo, así que las series nuevas no entran.
  `hash_codigo` sí cambia (código nuevo en `src/`), como ya pasaba desde F5.
- **Alineación TRM–FRED (decisión crítica)**: desfase −1 en días de lunes a viernes (la TRM de *t*
  con H.10 del día hábil anterior). Criterio del prompt: correlación de rendimientos con desfases
  −1, 0 y +1, solo datos hasta el 31-dic-2019; el −1 gana en las seis divisas y en la media de
  |r|. El rendimiento se mide entre filas consecutivas de la unión, para que TRM y H.10 cubran el
  mismo intervalo. Para el yuan la correlación se mide desde el 2005-07-22 (con el tipo fijo su
  rendimiento es cero). Registrado en `data/supuestos/registro.jsonl` (`divisas.desfase_fred`, con
  los SHA-256 de los insumos) y en `docs/supuestos.md`.
- **Régimen de cada fila**: el de la divisa en la fecha de su precio H.10 (no en la de la TRM);
  la banda colombiana manda (`banda_cop`). Lectura conservadora: el cambio de régimen se fecha
  cuando el precio observado ya lo refleja.
- **USD incluido en `divisas.csv`** (filas = la TRM), para que el formato largo tenga las siete
  divisas y la triangulación se pueda comprobar en el mismo archivo.
- **Validación de `divisas.csv` en `data/validacion.json`** (clave `processed/divisas.csv`): la
  calcula `python -m laboratorio.datos` en memoria desde `data/raw` (misma función que la
  limpieza). `test_datos` ahora ignora las claves `processed/…` al comparar con `data/raw`, y
  comprueba unicidad por (fecha, divisa) en `divisas.csv`. 19 saltos > 8 %; ninguno se borra.
  *Corregido el 17-nov-2026*: la versión anterior decía «todos con causa conocida» y nombraba
  causas sin fuente (entre ellas, ninguna verificada para el real en 2002 ni para el yen en
  2020). Se quitó la atribución; las causas solo se escribirán con fuente citada.
- **Reporte `reports/fase0_divisas.md`**: lee los datos y descarta todo lo posterior al
  31-dic-2019 al cargarlos. Cada cifra lleva `#hash`; los insumos se hashean solo con las filas
  anteriores al corte, así que cambiar datos posteriores no cambia el reporte (hay prueba). El
  reporte no escribe ningún año desde 2020 (hay prueba con expresión regular). Tres figuras:
  niveles base 100, volatilidad móvil (63 obs.) y correlaciones 2005-2014 / 2015-2019.
- **Desviación menor**: `validacion.json` (salida de `python -m laboratorio.datos`) también lista
  saltos posteriores a 2019 (uno, de JPY/COP). Es un archivo de datos, no el
  reporte exploratorio; se deja así para que la revisión manual sea completa.
- **`data/raw/MANIFEST.csv`**: solo se añadieron seis filas al final, como pide M1 paso 1
  (`git diff`: 6 inserciones, 0 borrados). No entra en ningún hash de datos publicado.
- **Qué se vio de 2020 en adelante de las divisas nuevas (para declararlo en M3)**: al
  comprobar que las series siguen vivas, los cinco últimos valores de cada una (9 al 13 de
  noviembre de 2026) y la última línea de cada descarga; al revisar `validacion.json`, la lista
  de saltos > 8 %, que incluye uno solo posterior a 2019 (JPY/COP, 2020-03-10; su tamaño se
  vio y no se repite aquí); y los conteos de días perdidos de `limpieza.json`, que abarcan
  toda la serie. No se calculó ni se
  miró ninguna otra estadística, figura ni tabla de 2020 en adelante.
  - *Añadido el 17-nov-2026 (previos de M2)*: hasta `main` en `7cb79fc`, `data/validacion.json`
    listaba con fecha y tamaño los saltos > 8 % desde 2020 de `divisas.csv`: uno, JPY/COP del
    2020-03-10. Desde M2 solo da conteos: `saltos_8pct_desde_corte` (JPY: 1) y, en las seis
    series FRED crudas, `saltos_desde_censura` (saltos > 5 % del archivo crudo desde 2020: BRL 1,
    MXN 2, las demás 0; sin fecha ni valor). Esos conteos también se vieron.

## 17-nov-2026 · Previos de M2 (revisión de M1 por el autor)
- **Reproducción de fichas** (corrección del autor al requisito de M5): la reproducción exacta
  se hace en el commit cuyo código tiene el `hash_codigo` de la ficha, con etiqueta
  `corrida-<id>`; en `main` se exige no regresión (tolerancia 0) solo para la ficha vigente
  `6506dbba3261`. Tabla y pruebas en `docs/reproduccion.md`. Ningún `ficha.json` se reescribe.
  - `d6f052613b7a` no tiene commit posible (creada antes del primer commit, `commit` nulo); la
    prueba de etiquetas la admite como única excepción, con esas dos condiciones comprobadas.
  - La prueba de etiquetas no se marca `lento` (tarda menos de 1 s): así corre en la CI y una
    ficha nueva sin etiqueta la rompe. La CI hace checkout con historial completo
    (`fetch-depth: 0`) para tener las etiquetas. La prueba de no regresión (unos 5 s) también
    corre en la CI; ver «Prueba 1b en la CI y fin de línea» en la sección de M2.
- **Criterio de la alineación TRM–FRED**: se eligió el desfase con la mayor correlación **en
  valor absoluto** entre los rendimientos logarítmicos de la TRM (COP por USD) y de «USD por X».
  El signo negativo es el esperado: si el dólar sube frente al peso, también suele subir frente a
  la otra divisa, y entonces «USD por X» baja. Por eso las correlaciones con desfase −1 son
  negativas (EUR −0,231; MXN −0,291; CNY −0,201; CHF −0,110; BRL −0,378; cifras con `#hash` en
  `reports/fase0_divisas.md`, sección 2, datos hasta el 31-dic-2019). Yen: +0,047 con desfase
  −1 (`#0ca08c212f`, 6.670 pares).
- **Saltos diarios > 8 % de `divisas.csv`: revisión manual** (ninguno se borra ni se ajusta).
  «Evento documentado» significa que una fuente primaria fecha un cambio de régimen o un anuncio
  oficial dentro del intervalo del rendimiento (del precio H.10 de la fila anterior al de la
  fila; la TRM de *t* va con el H.10 del día hábil anterior). Es coincidencia de fechas
  documentada, no un efecto medido. El tamaño es el cambio diario de X/COP (`#hash` de
  `reports/fase0_divisas.md`, sección 6).

  | Fecha (TRM) | Divisa | Intervalo H.10 | Tamaño | Evento documentado (fuente) | Se conserva |
  |---|---|---|---:|---|---|
  | 1994-01-04 | CNY | 1993-12-31 → 1994-01-03 | −33,2 % `#29d3f91346` | Unificación de los tipos de cambio de China: documento del directorio del FMI «China - Unification of Exchange Rates», EBD/94/1, 3-ene-1994 ([archivo del FMI](https://archivescatalog.imf.org/Details/archive/125118778)); la ficha del archivo no da la fecha de entrada en vigor | sí |
  | 1994-12-21 | MXN | 1994-12-19 → 1994-12-20 | −12,3 % `#0a657f6fc7` | La Comisión de Cambios aprueba «elevar 15 por ciento el techo de la banda» la noche del 19-dic-1994 (Banco de México, *Historia del Banco de México*, t. XIX, cap. VI, [«Desplome cambiario»](https://www.banxico.org.mx/elib/hbm/19/6.html); la fecha se deduce del orden del texto) | sí |
  | 1994-12-23 | MXN | 1994-12-21 → 1994-12-22 | −17,6 % `#b065960b27` | El peso «amaneció el referido 22 de diciembre con el sistema cambiario ya basado en la flotación libre» (misma fuente) | sí |
  | 1994-12-28 | MXN | 1994-12-23 → 1994-12-27 | −17,9 % `#d996a2da3f` | sin explicación verificada | sí |
  | 1995-01-04 | MXN | 1994-12-30 → 1995-01-03 | −8,6 % `#0fa832323f` | sin explicación verificada | sí |
  | 1995-01-31 | MXN | 1995-01-27 → 1995-01-30 | −12,8 % `#edcb8ca78d` | sin explicación verificada | sí |
  | 1995-02-01 | MXN | 1995-01-30 → 1995-01-31 | +11,8 % `#9726eefe5c` | sin explicación verificada | sí |
  | 1995-02-23 | MXN | 1995-02-21 → 1995-02-22 | −8,1 % `#dd9a0c0d41` | sin explicación verificada | sí |
  | 1995-03-07 | MXN | 1995-03-03 → 1995-03-06 | −8,3 % `#5fd569e8cb` | sin explicación verificada | sí |
  | 1995-03-10 | MXN | 1995-03-08 → 1995-03-09 | −10,2 % `#e281b42364` | sin explicación verificada | sí |
  | 1995-03-11 | MXN | 1995-03-09 → 1995-03-10 | +20,0 % `#b18ba4b32a` | sin explicación verificada | sí |
  | 1999-01-16 | BRL | 1999-01-14 → 1999-01-15 | −10,1 % `#c04950209a` | Comunicado 6.563 del 15-ene-1999: el BCB se abstiene de operar en el mercado ese día, «suspensão temporária do regime de bandas» ([BCB, Política Cambial 1999](https://www.bcb.gov.br/rex/MerCambio/Port/cambio991/1999-1Pol%C3%ADticaCambial.asp?frame=1)) | sí |
  | 1999-01-20 | BRL | 1999-01-15 → 1999-01-19 | −8,0 % `#464b7f7e3e` | Comunicado 6.565 del 18-ene-1999: «a partir daquela data, deixaria que o mercado definisse a taxa de câmbio» (misma fuente) | sí |
  | 1999-02-03 | BRL | 1999-02-01 → 1999-02-02 | +8,5 % `#35b603a3f8` | sin explicación verificada | sí |
  | 2002-08-09 | BRL | 2002-08-06 → 2002-08-08 | +9,2 % `#4a569d2d0b` | FMI, News Brief del 7-ago-2002, «IMF Managing Director Köhler Confirms Agreement with Brazil» (acuerdo de derecho de giro con US$30.000 millones adicionales) ([FMI](https://www.imf.org/external/np/sec/nb/2002/nb0285.htm)) | sí |
  | 2008-10-07 | JPY | 2008-10-03 → 2008-10-06 | +8,8 % `#76a3cb9db1` | sin explicación verificada | sí |
  | 2011-09-07 | CHF | 2011-09-02 → 2011-09-06 | −8,0 % `#da27a72e3a` | BNS, 6-sep-2011, «Swiss National Bank sets minimum exchange rate at CHF 1.20 per euro» ([BNS](https://www.snb.ch/en/publications/communication/press-releases/2011/pre_20110906)) | sí |
  | 2015-01-16 | CHF | 2015-01-14 → 2015-01-15 | +12,0 % `#b16684b8c5` | BNS, 15-ene-2015, «Swiss National Bank discontinues minimum exchange rate and lowers interest rate to -0.75%» ([BNS](https://www.snb.ch/en/mmr/reference/pre_20150115)) | sí |

  Desde el 2020-01-01 (sin fecha ni tamaño, solo conteo por divisa): JPY 1; EUR, MXN, CNY,
  CHF y BRL 0. Se conservan. Las fuentes se consultaron el 17-nov-2026; la página del BCB dice
  en su primera frase que la flotación rige «a partir de 15 de Janeiro de 1999», pero fecha el
  Comunicado 6.565 el 18-01-1999: la tabla usa la fecha de cada comunicado.
- **Regla desde ahora**: ninguna salida, validación ni registro de M1-M2 da valores de las
  divisas nuevas con fecha ≥ 2020-01-01; solo conteos. `python -m laboratorio.datos` aplica
  `divisas.CORTE_VISTO` a `divisas.csv` y a las seis series FRED crudas;
  `tests/test_divisas.py` lo verifica sobre `data/validacion.json`.
- **Prevención de H5**: `motor/ficha.registrar` (lo usa `compra_dolares.ejecutar`; todo caso
  futuro debe usarla en lugar de `guardar`) no escribe la ficha si `git status` muestra cambios
  sin commit, incluidos archivos nuevos, en `src/` o `data/` (`data/supuestos/` incluido), o si
  la carpeta no es un repositorio git. Al guardar, crea la etiqueta anotada `corrida-<id>` en HEAD;
  si ya existe (misma corrida) la deja. El caso lo comprueba antes de calcular y otra vez después
  de sembrar supuestos: si `sembrar` o `--actualizar-derivas` escribe en el registro, se niega con
  un mensaje que pide hacer commit del registro y volver a correr. La CLI devuelve código 3 con
  el mensaje. `data/processed/` está ignorado por git (se reconstruye desde `data/raw`), así que
  no cuenta como cambio. Descartado: hacer commit automático (tocaría el historial del autor).

## 17-nov-2026 · M2 (motor conjunto multidivisa)
- **Refactorización de `modelos/bootstrap.trayectorias`** en `indices_bloques` (antes
  `indices_estacionarios`, que queda como alias) y `aplicar_indices` (una serie `(n,)` o varias
  `(n, k)` con los mismos índices). Ningún número cambió: tres huellas SHA-256 de la salida
  anterior (entradas exactas, sin depender de la plataforma) y la prueba de no regresión de la
  ficha `6506dbba3261` pasan con el código nuevo; con una sola serie, `aplicar_indices` y
  `simular_conjunto(("USD",))` reproducen `trayectorias` bit a bit.
- **`motor/conjunto.simular_conjunto`**: factores TRM y «USD por X» (= X/COP ÷ TRM en la misma
  fecha de TRM de `divisas.csv`), fechas comunes sin relleno, un rendimiento de una fecha común a
  la siguiente (puede abarcar un festivo de EE. UU.), una sola secuencia de índices para todos.
  X/COP = suma de logaritmos: triangulación exacta (prueba con tolerancia relativa 1e-12).
  Generador `default_rng([semilla, n_fechas − 1])`. Etiqueta en el objeto y en el reporte:
  «motor conjunto, sin evaluación fuera de muestra hasta M3». `montecarlo.simular` no cambia.
- **Muestra común**: primera fecha posterior a la última fila con régimen `fijo`, `banda` o
  `banda_cop` de cada divisa de la corrida (USD incluido, así nunca entra la banda colombiana).
  Con CNY es el 2005-07-23 (TRM del sábado con el H.10 del viernes 22-jul-2005). El piso suizo
  (2011-2015) queda dentro: es un episodio con la divisa cotizando, no un régimen sin flotación.
  Un `desde` anterior a la muestra común es un error.
- **Variante filtrada**: cada factor con su propia σ EWMA (0,94), su σ̄² y su ρ, calculadas solo
  con los rendimientos de la muestra común (arranque de la EWMA como en `varianza_ewma`).
  Lectura conservadora: nada anterior a la muestra entra, ni siquiera como calentamiento.
- **Bloque común**: Politis-White de la TRM en la muestra común (máximo entre la serie y su
  valor absoluto, como `ajustar`). La alternativa `bloque="mediana"` (mediana de los factores de
  la corrida) está implementada y probada, pero no se reporta hasta M3: depende de las series de
  las divisas nuevas hasta el origen.
- **Correlación de la variante filtrada: supuesto CCC (decisión del autor, 17-nov-2026).** La
  prueba 6 (±0,05 frente a la correlación histórica) pasa con `bootstrap_est` (0,008 como máximo,
  origen 2019-12-31, 10.000 trayectorias) y no con `bootstrap_est_filtrado` (0,194). No es un
  error: el motor filtrado supone correlación condicional constante (CCC; Bollerslev, 1990).
  Remuestrea los choques estandarizados con su correlación y reescala cada factor con su σ del
  origen; eso no cambia la correlación de los factores, pero sí la de los cruces X/COP, que
  depende del peso de cada factor en la suma. Comparar con la correlación incondicional era el
  criterio equivocado (error del prompt, según el autor). Se descartan reescalar con una σ común
  (anula el filtrado, decisión ad hoc) y probar solo `bootstrap_est` (deja sin probar el motor
  principal). Pruebas de la variante filtrada:
  - factores, 21 pasos, 10.000 trayectorias: a ±0,005 de R_z (máximo medido 0,00498);
  - cruces, paso 1: a ±0,01 de la correlación implícita (`conjunto.correlaciones_paso1`).
  **Dos desviaciones respecto de lo pedido en esta segunda prueba**, sin aflojar la tolerancia:
  (1) la implícita usa la covarianza de los choques, Σ = D·C_z·D con C_z = S·R_z·S, y no
  D·R_z·D. El desvío de los z no es 1 (el del yuan es 1,46 con datos hasta 2019) y el remuestreo
  lo conserva; con R_z la «implícita» se aparta hasta 0,042 de la exacta y la prueba no
  convergería nunca (0,044 con 200.000 trayectorias). (2) Se usan 200.000 trayectorias con un
  solo paso (cuesta 0,1 s), no 10.000: con 10.000 el error de Monte Carlo de una correlación en
  un solo paso es del orden de 0,01, y el máximo en 21 pares fue 0,025, así que ±0,01 no se
  puede comprobar a ese tamaño. Con 200.000 la diferencia máxima es 0,002. El reporte tiene la
  tabla (histórica, choques sin reescalar, implícita, simulada) con datos hasta 2019-12-31 y la
  limitación: la correlación se supone constante y en episodios de estrés puede no serlo.
  Para M3: la cobertura de la canasta se prerregistra para ambas variantes (filtrada principal,
  `bootstrap_est` sensibilidad, como en el caso 1).
- **Reporte `reports/m2_conjunto.md`** (solo TRM; prueba de que ninguna línea con cifra nombra
  una divisa nueva): mismo origen (2026-11-14), semilla y 10.000 trayectorias. El conjunto da una
  mediana más baja que el motor evaluado (−6,4 % a 252 días) y bandas algo más estrechas (0,89
  veces a 252); la deriva con que entra cada muestra es 0,0110 % diario frente a 0,0358 %
  (cifras con `#hash` en el reporte), coherente con F5b: la banda arrastra la deriva.
- **Sin cifras de divisas nuevas desde 2020**: las pruebas de M2 con datos reales usan origen
  2019-12-31. El reporte solo muestra la TRM, salvo la sección 4 (correlaciones), que usa datos
  hasta 2019-12-31; una prueba lo comprueba línea por línea, también en el apéndice.
- **Prueba 1b en la CI y fin de línea.** La no regresión de `6506dbba3261` se había marcado
  `lento` porque falló en la CI. Se quitó la marca (decisión del autor: `lento` es solo por
  tiempo, y esta prueba es justo lo que la CI debe vigilar). Ahora compara todos los valores
  numéricos y textos de `resultado.json` con tolerancia 0, excluyendo solo los campos que son
  hashes de archivo (claves `hash`/`hash_*` o cadenas de 64 hexadecimales; hoy
  `resultado.json` no tiene ninguno). «Mismos datos» se comprueba archivo por archivo con el
  hash tal cual o, si no coincide, con el contenido llevado a CRLF. Una prueba aparte comprueba
  que los hashes de archivo coinciden tal cual cuando el archivo tiene CRLF (Windows) y que, en
  otro caso, la única diferencia es el fin de línea.
- **Limitación de fondo (sin corregir en M2):** `motor/ficha.hash_archivo` depende del fin de
  línea, así que los mismos datos dan hashes distintos en Windows (CRLF) y en Linux (LF): el
  `trm.csv` procesado de la ficha vigente da `641393c5…` en Windows y `b985843a…` con LF.
  Corrección propuesta, en un PR aparte después de fusionar M2: normalizar CRLF→LF en
  `motor/ficha.hash_archivo`, igual que ya hace `hash_codigo`, solo para fichas nuevas (las viejas
  se reproducen por su etiqueta). `backtest/ejecucion.hash_archivo` NO se toca: es el del
  prerregistro de la prueba final.

## 8-dic-2026 · PR aparte tras M2: hash de datos de las fichas sin depender del fin de línea
- **Qué cambia**: `motor/ficha.hash_datos` usa la nueva `hash_contenido` (SHA-256 con CRLF→LF,
  como `hash_codigo`). Los mismos datos dan el mismo hash de ficha en Windows y en Linux.
- **Alcance, más estrecho que lo propuesto en M2** (lectura conservadora, regla 8): M2 hablaba de
  normalizar `motor/ficha.hash_archivo`, pero esa función también la usan el respaldo
  (`sha256_hecho`, que debe ser el SHA-256 literal de `HECHO.json`), `motor/datos.hash_trm` y el
  reporte de M2. Se deja intacta y solo cambia el hash de datos de las fichas.
- **Solo fichas nuevas**: las anteriores (p. ej. `6506dbba3261`) hashearon los bytes tal cual y se
  reproducen en su etiqueta `corrida-<id>`. La prueba de Windows de `test_reproduccion` recalcula
  el hash de la ficha vigente a la manera antigua; se comprobó en una copia con los datos en CRLF.
- `backtest/ejecucion.hash_archivo` (prerregistro de la prueba final) no se toca.
- Tres pruebas nuevas en `tests/test_ficha.py` (escritas antes del cambio; la primera falló).

## 8-dic-2026 · M3 (borrador del prerregistro multidivisa)
- **Solo borrador, con parada obligatoria** (prompt, M3): `docs/prerregistro_multidivisa_borrador.md`
  con 11 preguntas abiertas (la 11, añadida con el cargador de desarrollo). No se escribió código de evaluación, no se calcularon hashes y no se
  leyó ningún dato de las divisas nuevas con fecha ≥ 2020-01-01.
- **Lecturas por defecto (regla 8, la más conservadora)**, cada una como pregunta en la sección 11:
  - Serie evaluada X/COP (no «USD por X»): es la que importa en Colombia; se declara que su mitad
    (la TRM 2020-2026) ya se vio.
  - Historia completa con bandas, igual que la prueba final con la TRM: empezar cada divisa en su
    flotación sería una elección nueva por divisa. El costo (deriva de la banda, F5b) se declara.
  - Mismas 14 variables de LightGBM, sin variables propias por divisa.
  - Familia de seis pruebas a h = 1 con Holm propio, separada de la de la prueba final.
  - Sin hipótesis a 5, 21 y 63 días (en la TRM ninguna se confirmó): solo descriptivos.
  - Sellos semanales; primera evaluación prospectiva a 63 días con ≥ 40 sellos vencidos.
  - El desarrollo de las seis divisas (< 2020) se corre después de las respuestas y antes del
    cierre, y sus cifras no pueden cambiar las hipótesis ya escritas.
- **Expectativas escritas antes de ver nada**: éxito plausible en MXN y BRL; EUR, CHF y JPY
  (reserva o refugio) pueden no confirmar; CNY se parece a la TRM. Un resultado mixto no es fracaso.
- **Cargador de desarrollo de las divisas nuevas** (paso 7 de M3, no depende de las respuestas):
  `backtest/datos_divisas.cargar_desarrollo_divisa` en un módulo nuevo; corta en 2020-01-01 al
  leer, como `cargar_desarrollo`, y rechaza USD. Pruebas con el archivo real (solo fechas y
  conteos anteriores al corte) y con un archivo sintético que trae fechas posteriores.
  `banda` = regímenes sin flotación (`banda_cop`, `banda`, `fijo`): provisional, pregunta 11.

## 8-dic-2026 · M3 (respuestas del autor, código y cierre del prerregistro multidivisa)
- **Respuestas**: «sí» a las 11 preguntas; donde hubiera duda, «la opción más sólida». Quedan todas
  las lecturas por defecto del borrador.
- **Entorno de la corrida (decisión tomada con esa indicación)**: se cierra y se corre en el entorno
  en la nube de la sesión (Linux, Python 3.13.18; versiones exactas en
  `requirements-prueba-multidivisa.txt`). Motivo: cerrar y correr en el mismo entorno es lo único
  que deja el candado verificable de punta a punta; cerrar aquí y correr en el PC del autor
  rompería el hash de entorno. Costo declarado: no es el entorno de la prueba final, y los hashes
  de `data/processed/` son los de LF (mismo contenido).
- **Comando de sellos después de la corrida** (misma indicación): escribir `laboratorio.pronostico`
  antes cambiaría el hash del código. Las reglas quedan fijadas en la sección 7 del prerregistro.
- **Candado común**: las funciones de `backtest/final.py` aceptan parámetros opcionales
  (prerregistro, etiqueta, prefijo de adendas, carpeta, archivos, paquetes). Con `None` usan las
  constantes de la prueba final: comportamiento idéntico (sus 55 pruebas pasan sin tocarlas).
  `backtest/final_divisas.py` las llama con las suyas; el hash de entorno suma `scikit-learn`.
- **Canasta**: `evaluar_canasta` en `final_divisas.py`; cada origen común desde 2020 con embargo 63,
  10.000 trayectorias, tres variantes (filtrada, sin filtrar, filtrada con bloque «mediana»).
- **Desarrollo** (`laboratorio.backtest desarrollo_divisas`, solo < 2020) corrido después de las
  respuestas y antes del cierre; sus cifras van en `reports/m3_desarrollo.md` y en la sección 5,
  sin cambiar ninguna hipótesis.
- **Pruebas del candado solo con datos sintéticos** (`tests/test_final_divisas.py`, como
  `test_prueba_final.py`): ninguna abre los datos reales desde 2020.

## 9-dic-2026 · M3 (corrida única retrospectiva)
- Corrida única el 9-dic-2026 de 00:10 a 00:42 (hora de Colombia), sin reanudaciones; `HECHO.json`
  con el SHA-256 de 202 archivos. El prerregistro quedó fechado antes en el commit `a5a6d17` y en
  un comentario del PR #6 (05:09:55 UTC); la etiqueta no se pudo subir desde la sesión (el proxy no
  lo permite): queda local y el autor la publica con un comando.
- **Resultado, sin reinterpretar**: 5 de 6 hipótesis confirmadas (EUR, JPY, CNY, CHF, BRL); MXN
  no confirmada. Es casi lo contrario de lo escrito antes de abrir los datos (se esperaba éxito en
  MXN y BRL y dudas en EUR, CHF y JPY): se publica tal cual. Cuatro de los cinco éxitos tienen
  p de Holm = 0,045, cerca del umbral; las mejoras son pequeñas (0,9 % a 2,1 %).
- Los `.csv.gz` de resultados (57 MB) no se versionan (regla del repo, igual que la prueba final,
  hallazgo I2 de F6): se entregaron al autor en un paquete y sus SHA-256 están en `HECHO.json`.

## 15-dic-2026 · M3 (comando de pronósticos sellados y primer sello)
- `laboratorio.pronostico` (`sellar`, `evaluar`) implementa la sección 7 del prerregistro
  multidivisa tal cual: LightGBM a 1 día, motor filtrado a 5, 21, 63 y 252, `sim_hist_pond` como
  referencia sellada el mismo día; un sello por semana ISO, el primer día hábil (si no, el sello
  exige un motivo y lo guarda); commit solo del archivo del sello; prueba de que ningún sello se
  edita después de su primer commit; sin prueba formal antes de 40 sellos vencidos.
- **Datos al día en otra carpeta** (`data/al_dia/`, fuera de git), como dice la sección 7:
  `data/raw/` y `data/processed/` siguen congelados. Fuentes de `data/raw/MANIFEST.csv`, leídas el
  15-dic desde el navegador integrado del PC del autor (la nube de la sesión no llega a esos
  sitios). Los 9 CSV de FRED y la TRM de Superfinanciera se reconstruyeron como «descarga anterior
  + filas nuevas» y se comprobó que su SHA-256 es idéntico al del archivo oficial completo de hoy.
  SUAMECA (tasa de política), TRM del Banco de la República e IPC del DANE se reutilizan de la
  descarga del 14-nov: la tasa de política sigue en 12,25 % (decisión de octubre, vigente desde el
  3-nov; la próxima es el 18-dic), así que el valor vigente que usa LightGBM es correcto.
- **Primer sello fuera de día** (martes 15-dic, no lunes 14): el comando no existía el lunes. Queda
  escrito en el sello. Desde la semana siguiente, el primer día hábil.

## 15-dic-2026 · M3 (sello semanal automático)
- `herramientas/sello_semanal.py` (fuera de `src/`: no cambia el hash del código) descarga las
  fuentes, limpia, comprueba la tasa de política, sella y sube la rama actual, sin intervención ni
  IA. Registro en `data/al_dia/sello.log`. `--en-seco` se detiene antes de sellar. Nunca pasa
  `--motivo-fuera-de-dia`: si el equipo está apagado el primer día hábil, la semana queda como hueco
  declarado (sección 7). «Ya hay sello» y «no es el primer día hábil» son éxito.
- **Todo o nada en las descargas**: si una falla o no es el CSV esperado, no se escribe ni se borra
  nada y no se sella. Las 10 descargas de la corrida en seco del 15-dic dan los mismos SHA-256 que
  los crudos del primer sello. Los exportes a mano que quedan viejos se apartan a
  `data/al_dia/anteriores/` (no se pueden volver a descargar).
- Si el `git push` de un sello falla, la corrida siguiente lo reintenta.
- **Tasa de política**: se compara con la portada de banrep.gov.co, que publica la tasa vigente y la
  fecha de la próxima decisión. Si no coinciden, no sella y pide reexportar SUAMECA. El sitio bloquea
  a los programas con un CAPTCHA (la corrida en seco quedó bloqueada) y **no se evade**: vale la
  última lectura mientras no llegue la siguiente decisión; después **no se sella** hasta leer el
  comunicado y registrar la tasa con `--confirmar-politica TASA --vigente-desde F --proxima-decision F`.
  Se prefiere un hueco a un sello con una tasa sin comprobar, porque un sello no se corrige.
- **Entorno**: los sellos automáticos salen del PC del autor (Windows, Python 3.11.9) y el primero
  salió de la nube (Linux, Python 3.13.18). Cada sello guarda sus versiones y su hash de entorno.

## 21-dic-2026 · M3 (segundo sello y cambio de la fuente de la TRM)
- **TRM**: la tarea de las 7:40 p. m. falló porque datos.gov.co retiró `rows.csv` (HTTP 410). El script
  baja ahora la misma tabla de la API (`resource/32sa-8pi3.csv`) y la guarda con el formato original;
  `data/raw/MANIFEST.csv` no se toca porque describe la descarga de noviembre. El histórico coincide fila
  por fila con los archivos del 14-nov y del 15-dic. El registro guarda el SHA-256 de la respuesta.
- **Tasa de política**: subió de 12,25 % a 12,5 % (decisión del 18-dic, vigente desde el 21-dic). Se
  reexportó SUAMECA con las mismas 55 columnas; ningún dato anterior cambió. Esta vez el script sí pudo
  leer la portada del Banco. La próxima decisión es el 29-ene-2027.
- **Segundo sello** (`pronosticos/2026-12-21.json`): lunes, primer día hábil, sin motivo fuera de día.

## 22-dic-2026 · M3 (el sello pasa a la nube)
- **Motivo**: el PC del autor no queda encendido los lunes por la noche, y un sello perdido no se recupera.
- `.github/workflows/sello.yml` corre el mismo `herramientas/sello_semanal.py` en GitHub Actions, con hora
  de Bogotá y el entorno del primer sello (Python 3.13.18, `requirements-prueba-multidivisa.txt`). Cuatro
  intentos por noche, porque GitHub puede atrasar una hora programada. El sello se sube directo a `main`.
- `herramientas/sello_de_la_semana.py` deja la ejecución en rojo si la semana debía tener sello y no lo tiene.
- `data/sello/` versiona lo que no se descarga solo: SUAMECA y la última lectura de la tasa de política.
  Las reglas del prerregistro (qué se sella, cuándo y con qué modelo) no cambian.

## 22-dic-2026 · M4 (semáforo de evidencia), delegada por el autor
- `motor/evidencia.py` calcula el estado de cada divisa × horizonte con `data/respaldo/prueba_final.json` (USD) y el
  nuevo `data/respaldo/prueba_multidivisa.json`. Este último lo genera `motor respaldo_divisas` con las funciones
  del reporte publicado, tras comprobar contra `HECHO.json` los resultados del paquete del autor (202 de
  202 SHA-256 coinciden). Una prueba lo compara con las cifras publicadas.
- **Confirmatoria que no pasó (MXN a 1 día; USD a 5, 21 y 63) = «descriptivo», no «sin respaldo».** La fase M4
  no lo decía. Su cobertura sí se midió, y el motivo escribe «confirmatoria no aprobada». La consecuencia es
  la misma en los dos estados: no hay pronóstico central.
- **La mediana exige además que el modelo sea el que pasó la prueba.** Una casilla respaldada no presta su
  respaldo a otro modelo.
- El rango mostrado va del 5 % al 95 %. A 1 día es de `lightgbm_cuantiles`, cuyas colas quedan cortas; por eso
  la cobertura de la tabla se rotula como la del motor de escenarios y no la de ese modelo.
- `reports/evidencia.md` usa cuantiles ya sellados: no pronostica de nuevo. No se regenera solo con cada sello.
- Este cambio altera `hash_codigo` en `main`, de donde sale el sello semanal desde el 22-dic. No toca nada que
  pronostique (`modelos/`, `backtest/`, `pronostico/` y los datos quedan iguales) y el sello registra su hash sin
  exigir que sea el mismo: los dos primeros ya difieren entre sí.
- **M7, parte de texto:** título, aviso con la frase exacta de la regla 3, resultados de M3 y estado de la
  evaluación prospectiva en el README. Las secciones del resultado, la cifra delicada y las garantías no cambian de
  contenido. La captura y el enlace de la web esperan a M6.

## 23-dic-2026 · M5 (caso `pagos_multidivisa`), delegada por el autor
- **La tercera cifra es la sensibilidad sin filtrar.** El prompt pedía ventanas, motor conjunto y «motor conjunto
  solo flotación». Los dos últimos son lo mismo: el motor conjunto ya solo usa la muestra común en flotación.
- **Cuotas: de hoy + 1 mes a hoy + n meses.** «X % hoy y el resto en cuotas» exige que las cuotas no empiecen hoy.
  Difiere del caso de los dólares, donde la primera de las 12 compras es hoy; el reporte lo dice.
- **«Cumple» se decide con las tres probabilidades.** Si no coinciden, la tabla dice con cuántas cumple, en vez de
  escoger una. El orden usa el motor conjunto, el principal de M3.
- **Primas del contrato a plazo: supuestos redondos.** Solo la del dólar tiene un orden de magnitud con datos del
  laboratorio (tasa de política menos fed funds). El reporte explica por qué no es comparable con comprar hoy
  sin contar lo que rinde el dinero.
- Se añadió la cobertura de la canasta de M3 a `data/respaldo/prueba_multidivisa.json` (campo `canasta`; lo demás no
  cambió) para citarla con su hash. Por eso cambian los hashes de `reports/evidencia.md`, no sus cifras.
- **Reproducción sin etiqueta.** La ficha nueva `489787d3dec5` creó su etiqueta, pero este entorno no puede subir
  etiquetas a GitHub. La prueba acepta ahora el campo `commit` de la ficha si está en la historia y su código
  coincide. La garantía es la misma; las fichas viejas conservan su etiqueta.

## 23-dic-2026 · M6 (página web) y M7 (cierre), delegadas por el autor
- **La mediana solo aparece en las casillas respaldadas.** M6 pedía «abanico con la mediana» y M4, ningún central
  sin respaldo. Manda M4, la lectura más conservadora: `web/datos.json` ni siquiera trae la mediana de las demás.
- **El abanico sale del último sello**, no de una simulación nueva: la página muestra lo que quedó guardado antes de
  conocer el resultado. Solo hay cinco plazos calculados; el borde entre ellos es una guía y la página lo dice.
- **El color del abanico es el estado de la evidencia** (azul o ámbar), siempre con símbolo y palabra.
- **Probabilidades sin decimales** en la web: los tres métodos difieren en varios puntos y una décima sugeriría una
  precisión que no hay. El reporte conserva los decimales.
- **La cuadrícula de 1.001 cuantiles del costo en cuotas** basta para recalcular cualquier presupuesto, porque toda
  mezcla es lineal en ese costo. Difiere de la ficha en menos de 0,1 puntos (hay prueba).
- **Publicación en el portafolio** (`johangb.github.io/demo/vektor-fx.html`) y no en el GitHub Pages de este
  repositorio: activarlo exige un ajuste que este entorno no puede cambiar. La copia trae sus datos y, si en `main` hay un
  `web/datos.json` más nuevo, lo lee. `.github/workflows/web.yml` lo regenera después de cada sello.
- **Historia de precios:** viene de los datos al día, que no están en git. Si faltan, se conserva la publicada.
- **M7:** captura y enlace en el README. Renombrar el repositorio a `vektor-fx` sigue siendo decisión del autor.
