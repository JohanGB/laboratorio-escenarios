# Prerregistro multidivisa (Vektor FX, M3)

**Estado: CERRADO. Confirmado por el autor el 8-dic-2026** («sí» a las 11 preguntas de la sección
11, con la instrucción de elegir la opción más sólida donde hubiera duda). Queda fechado por el
commit `M3: prerregistro multidivisa` y su etiqueta de git `prerregistro-multidivisa`; sin esa
etiqueta el comando de la evaluación no corre. Desde ese commit no se cambia ni una coma del
código, de los datos ni de este texto; un error de programa se corrige solo como adenda, con una
etiqueta nueva `prerregistro-multidivisa-adenda-N` (la original no se mueve ni se borra).

Es un documento **nuevo e independiente**: el prerregistro original (`docs/prerregistro.md`) y sus
etiquetas no se tocan. El código de la evaluación es `src/laboratorio/backtest/final_divisas.py`
(constantes en `backtest/multidivisa.py`; reporte en `reportes/prueba_multidivisa.py`).

No es asesoría financiera; los rangos describen incertidumbre estadística, no promesas.

## 1. Qué es esta evaluación y qué no es

- Son **dos** evaluaciones distintas, con estatus distinto:
  1. **Retrospectiva (2020-01-01 en adelante), «parcialmente vista».** Se corre una sola vez,
     con candado, sobre las **seis divisas nuevas** frente al peso: EUR, MXN, JPY, CNY, CHF y BRL.
     USD/COP **no se vuelve a evaluar**: su prueba final ya se hizo y su conclusión no se
     reinterpreta (h = 1 confirmado con mejora ≈ 2 %; 5, 21 y 63 no confirmados; 126 y 252
     descriptivos).
  2. **Prospectiva (lo que de verdad nadie ha visto).** Pronósticos sellados con fecha y hash,
     que se puntúan solo cuando su horizonte vence (sección 7).
- **La retrospectiva no es una muestra ciega, y por dos razones que se declaran juntas:**
  - **Mitad conocida de cada cruce.** X/COP = TRM × (USD por X). La TRM de 2020 a 2026 ya se vio
    entera (análisis exploratorio, caso «compra de dólares», prueba final). Cualquier rendimiento
    de X/COP desde 2020 es la suma del rendimiento de la TRM, ya conocido, y del de USD por X.
  - **Lo que se vio de las divisas nuevas desde 2020** (registro completo en `docs/decisiones.md`,
    M1 y previos de M2): los cinco últimos valores de cada serie FRED (9 al 13 de noviembre de
    2026) y la última línea de cada descarga; un salto > 8 % de JPY/COP el 2020-03-10, con fecha y
    tamaño (listado en `data/validacion.json` hasta `7cb79fc`); los conteos de saltos que hoy da
    ese archivo (`saltos_8pct_desde_corte`: JPY 1; `saltos_desde_censura` en las series FRED
    crudas: BRL 1, MXN 2, las demás 0), y los conteos de días perdidos de `limpieza.json`. Nada
    más: ninguna figura, estadística ni tabla de 2020 en adelante.
  - El reporte lo dirá con estas palabras: «evaluación retrospectiva parcialmente vista: la TRM
    del periodo ya se conocía y de las divisas nuevas se vieron los datos listados en la sección 1
    del prerregistro multidivisa».
- **Los datos de prueba no se usaron para elegir ni ajustar nada.** Las hipótesis, el catálogo y
  las métricas se fijan en este documento antes de abrirlos, y la elección del catálogo no
  depende de ningún resultado de las divisas nuevas (sección 3).
- La evaluación retrospectiva es el comando de la sección 10, corrido una vez, y nada más.
  Llamar a sus funciones sueltas desde una consola o un cuaderno no cuenta y, si ocurriera, se
  declara en el reporte (igual que la sección 1 del prerregistro original).

## 2. Datos

- `data/processed/divisas.csv` (formato largo: fecha, divisa, cop_por_unidad, ret_log, régimen;
  X/COP = TRM × USD por X con el H.10 del día hábil anterior, desfase −1, sin relleno) y los tres
  archivos de la prueba final que usa `lightgbm_cuantiles` (`trm.csv`, `externas_diario.csv`,
  `tasas_diarias.csv`). Sus hashes van en la sección 10. **No se actualizan datos, Python ni
  bibliotecas entre el cierre de este prerregistro y la corrida retrospectiva.**
- **Entorno de la corrida**: el entorno en la nube de la sesión de Claude Code (Linux, Python
  3.13.18), no el PC del autor (Windows, Python 3.11.9, el de la prueba final). Las versiones
  exactas están en `requirements-prueba-multidivisa.txt` y dentro del hash de entorno. Los
  archivos de `data/processed/` se regeneran desde `data/raw/` con fin de línea LF, así que su
  hash no es el de la prueba final (p. ej. `trm.csv`: `b985843a…` con LF frente a `641393c5…`
  con CRLF; mismo contenido).
- **Serie evaluada: el rendimiento logarítmico de X/COP** (pesos por unidad de la divisa), que es
  lo que le importa a quien compra o vende la divisa en Colombia. No se evalúa «USD por X» por
  separado. Ver la pregunta 2.
- **Sin relleno.** Si en una fecha de la TRM falta el H.10 (festivo de EE. UU.), esa fila no
  existe para X/COP; el rendimiento a h se mide en filas de la serie de X/COP, como en `limpieza.py`.
- **Desarrollo de las divisas nuevas: solo datos anteriores a 2020-01-01**, con el protocolo de
  `backtest/particion.py`: origen móvil desde 2005-01-03 o desde el inicio de la flotación si es
  posterior (CNY: 2005-07-22), reajuste cada 21 orígenes, embargo = h máximo, horizontes 1, 5, 21
  y 63, los 11 cuantiles del protocolo. Ventana de estimación expansiva.
- **Inicio de la historia que ve cada modelo** (ver la pregunta 3): toda la historia disponible de
  X/COP, como en la prueba final, incluidos los tramos de banda colombiana (1991-1999) y los de
  banda o tipo fijo de la divisa (MXN antes del 22-dic-1994, BRL antes del 18-ene-1999, CNY antes
  del 22-jul-2005). Motivo: es exactamente lo que hizo la prueba final con la TRM; cambiarlo para
  las divisas nuevas sería elegir la muestra por divisa. El costo (la deriva de la banda que
  señaló F5b) se declara, no se corrige.
- Prueba de fuga obligatoria (prompt, M3 paso 7): durante el desarrollo, **ningún dato de las
  divisas nuevas con fecha ≥ 2020-01-01 existe en memoria**. Se implementa como `cargar_desarrollo`:
  el cargador corta al leer y lanza error si encuentra una fecha posterior; una prueba lo comprueba
  con el archivo real y con uno sintético que trae datos posteriores.

## 3. Modelos (catálogo reducido y cerrado)

Siete modelos, iguales para las seis divisas, con los hiperparámetros de la prueba final (sección
3 del prerregistro original) y semilla 20240501. Ninguno se agrega ni se quita después.

| modelo | reajuste | papel |
|---|---|---|
| caminata_aleatoria | 21 | referencia |
| sim_hist_pond | 21 | línea base de las hipótesis (λ = 0,994) |
| ewma_0.94 | 21 | referencia |
| bootstrap_est | 21 | motor conjunto, variante de sensibilidad |
| bootstrap_est_filtrado | 21 | motor conjunto, variante principal |
| gjr_t | 21 | referencia paramétrica |
| lightgbm_cuantiles | 63 | candidato de las hipótesis |

- **Por qué estos siete y no los 17:** correr 17 × 6 multiplica el costo y las comparaciones. La
  lista viene del prompt y se fijó mirando solo resultados de la TRM; ningún resultado de las
  divisas nuevas intervino.
- **Características de `lightgbm_cuantiles` para X/COP** (ver la pregunta 4): las 8 internas
  (`lsig`, `lratio`, `z1`, `z5`, `z21`, `z63`, `dist252`, `banda`) calculadas sobre la serie de
  X/COP, y las 6 externas de la prueba final (`brent30`, `fed90`, `dolar30`, `pol90`, `fed`,
  `pol`) con los mismos rezagos de publicación. Son las mismas 14 variables, sin agregar ninguna
  propia de cada divisa: agregar variables por divisa sería una elección nueva hecha con
  conocimiento del mercado y abriría muchas más decisiones.
- Corrida larga (126 y 252 días): los mismos siete, sin `lightgbm_cuantiles`, solo descriptiva.

## 4. Métricas y pruebas

Las mismas de la sección 4 del prerregistro original, sin cambios:

- Pérdida principal: CRPS aproximado con los 11 cuantiles del protocolo.
- Diebold-Mariano unilateral, varianza HAC (Bartlett, h − 1 + ⌊4(n/100)^(2/9)⌋ rezagos),
  corrección de Harvey-Leybourne-Newbold.
- Holm con α = 0,05 dentro de la familia confirmatoria (sección 5).
- Descriptivas: MCS, Kupiec y Christoffersen, Basilea, ES y Z2, PIT, acierto direccional y
  coberturas, por divisa y horizonte.

## 5. Hipótesis confirmatorias y criterio de éxito

**Familia de seis pruebas, una por divisa nueva, todas a h = 1:**

| hipótesis | divisa | candidato | línea base | prueba | en desarrollo (CRPS/base; p con Holm) |
|---|---|---|---|---|---|
| H_EUR | EUR/COP | lightgbm_cuantiles | sim_hist_pond | DM unilateral, HAC con h − 1 | 0,995; p = 0,059 |
| H_MXN | MXN/COP | lightgbm_cuantiles | sim_hist_pond | ídem | 0,988; p = 0,002 |
| H_JPY | JPY/COP | lightgbm_cuantiles | sim_hist_pond | ídem | 0,986; p < 0,001 |
| H_CNY | CNY/COP | lightgbm_cuantiles | sim_hist_pond | ídem | 0,970; p < 0,001 |
| H_CHF | CHF/COP | lightgbm_cuantiles | sim_hist_pond | ídem | 0,992; p = 0,021 |
| H_BRL | BRL/COP | lightgbm_cuantiles | sim_hist_pond | ídem | 0,984; p < 0,001 |

- **Columna «en desarrollo»** (`reports/m3_desarrollo.md`, solo datos < 2020, calculada después de
  escribir las hipótesis): no cambia ninguna. En desarrollo LightGBM tuvo menor error en las seis
  y evidencia en cinco; EUR quedó en p = 0,059. Las expectativas de abajo se escribieron antes de
  calcularla y se dejan como estaban.
- **Éxito en una divisa** = el CRPS medio del candidato es menor que el de la línea base **y** el
  p-valor de Diebold-Mariano, ajustado por Holm entre las seis, es menor que 0,05.
- Cualquier otro resultado es **«no confirmado»**. p = 0,051 es no confirmado.
- La familia de seis es independiente de la familia de cuatro de la prueba final: no se combinan
  ni se reajusta aquella con estas (ver la pregunta 5).
- **Qué se espera y qué no** (escrito antes de ver nada):
  - Se espera éxito en **MXN y BRL**, cuyo comportamiento frente al dólar se parece más al del
    peso colombiano (monedas emergentes ligadas a materias primas y al apetito global por riesgo).
  - **EUR, CHF y JPY** son monedas de reserva o refugio: en episodios de estrés pueden moverse en
    sentido contrario al peso, y el modelo, entrenado con variables pensadas para la TRM, puede no
    capturarlo. Un «no confirmado» en ellas es plausible.
  - **CNY** es una flotación administrada: su rendimiento frente al dólar es pequeño, así que
    CNY/COP se parece mucho a la TRM. Un éxito ahí diría poco nuevo.
  - **Un resultado mixto no es un fracaso**: es lo esperado.
- «Éxito» solo dice que el error promedio fue menor; el tamaño de la mejora (CRPS/base) se publica
  al lado. No dice nada de las colas.
- **A 5, 21 y 63 días no hay hipótesis confirmatoria.** La prueba final ya mostró que ningún
  modelo supera a su línea base en la TRM; para las divisas nuevas esos horizontes son
  descriptivos (CRPS, coberturas y MCS por divisa). Ver la pregunta 6.

## 6. Motor conjunto: cobertura de una canasta

- **Canasta fija**: 1/3 USD, 1/3 EUR y 1/3 MXN, valorada en pesos (por cada peso invertido el día
  del origen, un tercio en cada divisa, sin rebalanceo dentro del horizonte).
- Orígenes: cada fecha común a USD, EUR y MXN desde 2020-01-01 hasta la última que deja 63
  fechas comunes después (el mismo embargo para 21 y 63). En cada origen, `simular_conjunto`
  con datos solo hasta el origen, 10.000 trayectorias y semilla 20240501; el rendimiento de la
  canasta es ln Σ w_i·exp(r_i) (sin rebalanceo). Se publican también las coberturas del 90 %.
- Horizontes: **21 y 63 días**. Variantes: **`bootstrap_est_filtrado` principal** y
  **`bootstrap_est` sensibilidad** (decisión de M2), las dos con el bloque común de la TRM.
- Se publica la cobertura del intervalo del 95 % con intervalo binomial exacto y **n efectivo =
  n/h**: unas 80 ventanas independientes a 21 días y unas 27 a 63 (el número exacto lo da la
  corrida). A 63 días la advertencia de «pocas ventanas» va siempre, salga como salga.
- **No hay aprobado ni rechazado** para la canasta: es descriptiva. Si 0,95 queda fuera del
  intervalo binomial, la advertencia acompaña cada cifra que use el motor conjunto (M4 y M5).
- **Sensibilidad del bloque** (pendiente de M2): se reporta también con `bloque="mediana"`
  (mediana del tamaño de bloque de los factores), sin cambiar la variante principal.
- La etiqueta «motor conjunto, sin evaluación fuera de muestra hasta M3» se reemplaza por la
  cobertura observada, sea cual sea.

## 7. Evaluación prospectiva (pronósticos sellados)

- `python -m laboratorio.pronostico sellar`: con los datos al día, escribe
  `pronosticos/AAAA-MM-DD.json` con los 11 cuantiles de las siete divisas (USD incluida) a 1, 5,
  21, 63 y 252 días, el modelo que los produjo, el origen, y los hashes de código, entorno y datos;
  luego hace commit.
- **Cuándo se escribe este comando**: después de la corrida retrospectiva (escribirlo antes
  cambiaría el hash del código y bloquearía la corrida). Las reglas de esta sección quedan fijadas
  aquí; el código las implementa tal cual.
- **Qué modelo sella** (ver la pregunta 7): a 1 día, `lightgbm_cuantiles`; a 5, 21, 63 y 252
  días, `bootstrap_est_filtrado` (el motor). Se sella aunque la evaluación retrospectiva no
  confirme nada: el sello existe para medir, no para presumir.
- **Los sellos no se editan nunca.** Una prueba recorre el historial de git y falla si algún
  archivo de `pronosticos/` cambió después de su primer commit.
- `python -m laboratorio.pronostico evaluar`: puntúa solo los sellos cuyo horizonte ya venció
  y escribe un reporte con CRPS frente a `sim_hist_pond` sellada el mismo día, cobertura y n.
- **Cuándo se evalúa** (escrito ahora para no elegirlo después):
  - Frecuencia: un sello **semanal**, el primer día hábil de cada semana.
  - **Primera evaluación a 63 días, cuando haya ≥ 40 sellos semanales con horizonte vencido**
    (unos 12 meses desde el primer sello). Antes de eso solo se publica el conteo.
  - A 1, 5 y 21 días se publica el avance cada trimestre, como descriptivo, sin prueba formal
    hasta tener ≥ 40 sellos.
  - **A 252 días no habrá resultado durante más de un año**, y con 40 sellos solapados apenas
    habrá uno o dos años independientes: será solo descriptivo. Se acepta.
- Una semana sin sello (no se corrió el comando) queda como hueco declarado; no se sella después
  con fecha atrasada (el commit lo delataría).

## 8. Qué se publica pase lo que pase

`reports/prueba_multidivisa.md`, completo, con éxitos y fracasos (misma estructura que la sección 8
del prerregistro original): declaraciones de la sección 1; las seis pruebas confirmatorias con
CRPS/base y p con y sin Holm; por divisa y horizonte, CRPS y coberturas de los siete modelos, con
covid 2020 y estrés 2022 aparte; VaR en dos colas; MCS; Basilea; ES y Z2; PIT; acierto
direccional; 126 y 252 con n efectivo; la tabla de la canasta (dos variantes y sensibilidad del
bloque) con sus advertencias. También los metadatos de cada corrida (`runs/prueba_multidivisa/`),
`INICIADA.json`, `HECHO.json` y el commit. Todo cálculo posterior se titula «análisis posterior
(no confirmatorio)».

## 9. Puertas (mecanismo heredado de la prueba final)

Se reutiliza el candado de `backtest/final.py`, **extrayendo lo común a una función sin cambiar
el comportamiento de la prueba final** (sus pruebas deben seguir pasando byte a byte, incluida la
verificación de `--verificar` en la etiqueta `prerregistro-adenda-1`). Constantes nuevas en
`backtest/final_divisas.py`:

| puerta | cómo queda cerrada |
|---|---|
| Correr dos veces | `runs/prueba_multidivisa/HECHO.json` impide repetir; sin opción de forzar |
| Cambiar el código tras ver algo | hash de `src/**/*.py` (fin de línea normalizado) |
| Editar el prerregistro | idéntico al del commit con la etiqueta `prerregistro-multidivisa` (o la última `prerregistro-multidivisa-adenda-N`) |
| Otra biblioteca que mueva los números | hash de entorno con Python, numpy, pandas, scipy, statsmodels, arch, lightgbm **y scikit-learn** (el original no lo cubría) |
| Datos distintos | hashes de `divisas.csv` y de los tres archivos que usa `lightgbm_cuantiles` |
| Abrir sin rastro | `INICIADA.json` antes de leer los datos |
| Mirar cifras mientras corre | solo nombre y estado de cada modelo |
| Elegir la línea base | fijada en la sección 5 y en el código |
| Quitar una divisa a la que le fue mal | las seis están en la familia y en el reporte; no se quita ninguna |

Puertas que no se pueden cerrar y se declaran: los datos ya vistos (sección 1); borrar
`HECHO.json`; funciones sueltas sin candado; el motor (`motor/datos.py`, `motor/conjunto.py`) lee
`divisas.csv` completo sin candado (por eso, entre la etiqueta y la corrida, **no se corre el motor
conjunto ni el caso**); y la poca potencia a 63 días.

## 10. Hashes, semilla y comando

Semilla de todos los modelos, del MCS y de la canasta: 20240501.

Definitivos, calculados al cerrar (9-dic-2026) con `python -m laboratorio.backtest multidivisa --hashes`:

- `hash_codigo`: `a05d374c529d7a052e5ce31c73481e4217344ca9c46ec78447ec2f5285725c40`
- `hash_entorno`: `c9bf08d435a49a2c`
- `hash_divisas_csv`: `ee33ad13dbe1055f`
- `hash_trm_csv`: `b985843a1b9b5d25`
- `hash_externas_diario_csv`: `82e5f7dfd56b5ad0`
- `hash_tasas_diarias_csv`: `59efa66a2974bc80`

Entorno: python 3.13.18, numpy 2.5.3, pandas 3.0.5, scipy 1.18.1, statsmodels 0.15.0, arch 9.0.0, lightgbm 4.7.0, scikit-learn 1.9.1. (`requirements-prueba-multidivisa.txt`).

Cómo se cerró este prerregistro (hecho una vez, tras las respuestas de la sección 11):

```
git mv docs/prerregistro_multidivisa_borrador.md docs/prerregistro_multidivisa.md
PYTHONPATH=src python -m laboratorio.backtest multidivisa --hashes
git commit -am "M3: prerregistro multidivisa"
git tag prerregistro-multidivisa
```

Comandos de la evaluación (y ningún otro):

```
PYTHONPATH=src python -m laboratorio.backtest multidivisa --verificar
PYTHONPATH=src python -m laboratorio.backtest multidivisa
```

`--verificar` compara los seis hashes y el estado de git sin leer ningún dato. El segundo comando escribe `runs/prueba_multidivisa/INICIADA.json` antes de leer los datos, no imprime ninguna cifra mientras corre y al terminar deja `reports/prueba_multidivisa.md` y `runs/prueba_multidivisa/HECHO.json`. Una adenda (solo por error de programa) se agrega al final como «## N. Adenda N», con commit y etiqueta nuevos `prerregistro-multidivisa-adenda-N`.

## 11. Preguntas al autor y sus respuestas

**Respondidas por el autor el 8-dic-2026: «sí» a las 11**, con la indicación de que, donde hubiera
duda, se eligiera la opción más sólida. Quedan, por tanto, todas las lecturas por defecto. Las dos
precisiones tomadas con esa indicación están en `docs/decisiones.md` (entorno de la corrida y
momento en que se escribe el comando de sellos). Las preguntas, tal como se hicieron:

1. **Parcialmente vista.** ¿Aceptas que el reporte llame a la retrospectiva «parcialmente vista» y
   liste exactamente lo visto (sección 1)? Ejemplo: de la TRM de 2020 lo sabemos todo; del euro de
   2020 solo sabemos que no hubo saltos > 8 %; lo que nadie ha visto es si el rango que daba cada
   modelo para el euro al día siguiente acertó.
2. **Qué serie se evalúa.** ¿Aceptas evaluar X/COP (pesos por unidad) y no «USD por X»? Ejemplo:
   a quien compra euros en Bogotá le importa cuántos pesos paga, no cuántos dólares vale el euro.
   El costo: la mitad de cada cruce es la TRM, ya vista.
3. **Historia con bandas.** ¿Aceptas que los modelos estimen con toda la historia de X/COP,
   incluidos los años de banda (de Colombia hasta 1999; de México hasta 1994; de Brasil hasta
   1999; del yuan fijo hasta 2005), como hizo la prueba final con la TRM? La alternativa (empezar
   cada divisa en su flotación) tiene sentido, pero sería una elección nueva hecha por divisa, y
   F5b mostró que la banda arrastra la deriva: el reporte lo repetirá.
4. **Variables de LightGBM.** ¿Aceptas las mismas 14 variables de la TRM (petróleo, tasa de la
   Fed, índice del dólar, tasa del Banco de la República), sin agregar ninguna por divisa (p. ej.
   la tasa del BCE para el euro)? Ejemplo: así no se ajusta nada «a la medida» de cada moneda,
   aunque el modelo quede peor armado para el yen o el franco.
5. **Familia de seis, aparte.** ¿Aceptas que las seis pruebas formen su propia familia (Holm entre
   seis) y que no se mezclen con las cuatro de la prueba final? Ejemplo: si el euro sale con p =
   0,03 sin ajustar, con Holm entre seis puede quedar «no confirmado»; no se rescata.
6. **Solo a 1 día.** ¿Aceptas que no haya hipótesis a 5, 21 ni 63 días (solo descriptivos), porque
   en la TRM ningún modelo superó a su línea base a esos plazos? La alternativa (agregar 18 pruebas
   más) bajaría mucho la potencia de las seis que sí tienen sentido.
7. **Qué se sella.** ¿Aceptas sellar LightGBM a 1 día y el motor filtrado en los demás horizontes,
   cada semana, y evaluar a 63 días solo con ≥ 40 sellos vencidos (≈ 12 meses)? Ejemplo: dentro
   de un año sabremos si el rango a 3 meses del motor acertó en el porcentaje prometido; antes no.
8. **Canasta.** ¿Aceptas la canasta 1/3 USD, 1/3 EUR, 1/3 MXN, a 21 y 63 días, solo descriptiva y
   con las dos variantes del motor? Ejemplo: si de cada 100 rangos del 95 % la canasta queda
   dentro 88 veces, se publica con esa advertencia; no se cambia de motor.
9. **Desarrollo antes del cierre.** ¿Aceptas correr el desarrollo de las seis divisas (solo datos
   < 2020) **después** de tu respuesta y **antes** de cerrar, publicar sus cifras en la sección 5
   como «en desarrollo», y que esas cifras **no puedan cambiar** las hipótesis ya escritas?
   Ejemplo: si en desarrollo LightGBM pierde contra la línea base en el yuan, la hipótesis del
   yuan se mantiene igual y lo más probable es que salga «no confirmada».
10. **Datos y entorno congelados.** ¿Aceptas no actualizar `divisas.csv`, la TRM ni ninguna
    biblioteca entre el cierre y la corrida retrospectiva? La evaluación prospectiva sí actualiza
    datos, pero en otro comando y en otra carpeta, y nunca antes de la corrida retrospectiva.

11. **Qué cuenta como «banda» para LightGBM.** La variable `banda` de la TRM marca la banda
    colombiana. Para X/COP, ¿aceptas que marque cualquier régimen sin libre flotación conocido en
    tiempo real (banda colombiana, banda de la divisa o tipo fijo), y que el piso suizo y la
    flotación administrada del yuan cuenten como cotización, como se decidió en M2? Ejemplo: el
    peso mexicano antes de diciembre de 1994 cuenta como «banda»; el franco suizo de 2011 a 2015,
    no. Ya implementado así, provisionalmente, en `backtest/datos_divisas.py`.
