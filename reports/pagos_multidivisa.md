# Caso: pagos en varias divisas

> **No es asesoría financiera; los rangos describen incertidumbre estadística, no promesas.** Este reporte compara estrategias; no dice cuál elegir.

Generado por `python -m laboratorio.motor pagos_multidivisa`. Cada cifra lleva un `#hash` que remite al apéndice.
Montos, plazo, presupuesto, tolerancia y primas son valores **ILUSTRATIVOS**.

## Los pagos

Hay que pagar esto dentro de 6 `#bc13666503` meses. Los niveles son del 2026-11-14, la última fecha de los
datos versionados.

| Divisa | Monto | Pesos por unidad | Valor hoy | Prima anual del contrato a plazo (ILUSTRATIVA) |
|---|---:|---:|---:|---:|
| EUR | 4.000 `#b4b7248c97` | 3.659,65 COP/EUR `#581820b734` | 14.638.587 COP `#1e9c5dcffc` | 10,0 % efectivo anual `#818f95ffd5` |
| CNY | 20.000 `#05b74428c5` | 497,18 COP/CNY `#fb6545be90` | 9.943.637 COP `#06e890b247` | 10,0 % efectivo anual `#23c4e61940` |
| USD | 3.000 `#577871260e` | 3.316,70 COP/USD `#ae48bd1de2` | 9.950.100 COP `#af4f3bddd2` | 8,5 % efectivo anual `#e7824c161c` |

Comprar todo hoy cuesta 34.532.324 COP `#7f724d6656`. El presupuesto es 36.258.940 COP `#6ef1bf86da`: ese costo más 5,0 % `#56d45c32ce`.

## Tu tolerancia

Con una probabilidad máxima aceptable de superar el presupuesto de 10,0 % `#47a1718503`:

| Estrategia | Costo mediano (motor) | Percentil 95 (motor) | P(superar): ventanas | P(superar): motor | P(superar): sensibilidad | ¿Cumple la tolerancia? |
|---|---:|---:|---:|---:|---:|---|
| Comprar todo hoy | 34.532.324 COP `#7f724d6656` | costo cierto | 0,0 % `#492b1e1054` | 0,0 % `#492b1e1054` | 0,0 % `#492b1e1054` | cumple |
| Contrato a plazo (prima ILUSTRATIVA) | 36.146.410 COP `#08b81f3f93` | costo cierto | 0,0 % `#da2ff2192c` | 0,0 % `#da2ff2192c` | 0,0 % `#da2ff2192c` | cumple |
| Mixto: 75 % hoy, resto en cuotas | 34.586.047 COP `#e30f3c9412` | 35.623.564 COP `#6a7216f97b` | 0,1 % `#162c436772` | 0,5 % `#e49999d952` | 0,3 % `#e24b6c53f5` | cumple con los tres métodos |
| Mixto: 50 % hoy, resto en cuotas | 34.639.771 COP `#42957a0d63` | 36.714.804 COP `#1e18d83bee` | 7,1 % `#dc041c1cb1` | 9,5 % `#9851412129` | 7,2 % `#3805fe70e9` | cumple con los tres métodos |
| Mixto: 25 % hoy, resto en cuotas | 34.693.494 COP `#92840b4032` | 37.806.044 COP `#576ef1ead9` | 13,5 % `#e71e93860a` | 19,2 % `#ec0f1f12d9` | 14,2 % `#757a3d766d` | no cumple con ninguno |
| Todo en cuotas mensuales | 34.747.218 COP `#a61359ad21` | 38.897.285 COP `#eeada95591` | 19,7 % `#4fd4f0c020` | 26,2 % `#8c785f3088` | 20,6 % `#e1b6463018` | no cumple con ninguno |

Están en orden de P(superar) según el motor. El orden no es una preferencia: no mide lo que cuesta tener el dinero
hoy, ni el cupo de crédito que pide un contrato a plazo. La mediana resume escenarios; no es un pronóstico.

**Respaldo: sin respaldo fuera de muestra.** Lo más cercano que se midió es otra canasta (un tercio en dólares, un tercio en euros y
un tercio en pesos mexicanos), con el mismo motor y su intervalo del 95 %: a 21 días, 0,969 `#aeda36a806` (intervalo de 0,91 `#ad62b3728b` a 1,00 `#bdc00960e0`, 74 `#53beca609b` ventanas independientes); a 63 días, 0,974 `#56b5d97126` (intervalo de 0,80 `#d8ad429529` a 1,00 `#96474c25b4`, 25 `#d353574bcf` ventanas independientes). Este caso
usa otros montos, otra divisa (yuan), un plazo más largo y un costo promedio en vez de un valor final.

## Por qué difieren los tres métodos

| Método | Cambio mediano de la canasta hasta el pago | Desvío de ese cambio |
|---|---:|---:|
| Ventanas históricas | 0,6 % `#d1ebfbacda` | 8,7 % `#939279c2ae` |
| Motor conjunto (principal) | 1,2 % `#8f83e55e39` | 9,9 % `#e2fac5579f` |
| Motor conjunto sin filtrar (sensibilidad) | 0,5 % `#15d1248930` | 8,9 % `#12226ab314` |

- **Ventanas históricas:** repite lo que pasó en 4.916 `#24d6acf954` ventanas desde 2005-07-23. Se traslapan:
  equivalen a unas 42 `#bbf718e397` independientes.
- **Motor conjunto:** remuestrea choques divididos por la volatilidad de su época y los lleva a la de hoy. Si hoy
  el mercado está más agitado que su promedio, los escenarios se abren.
- **Sin filtrar:** remuestrea los cambios diarios tal como ocurrieron, sin mirar la volatilidad de hoy.

Los tres usan solo años de flotación y conservan cómo se movieron juntas las divisas. El motor supone que esa
relación no cambia, y en una crisis puede cambiar.

| Estrategia | Ventanas: mediana | Ventanas: p95 | Motor: mediana | Motor: p95 | Sensibilidad: mediana | Sensibilidad: p95 |
|---|---:|---:|---:|---:|---:|---:|
| Todo en cuotas mensuales | 34.699.326 COP `#e13a605425` | 38.550.450 COP `#071a54c828` | 34.747.218 COP `#a61359ad21` | 38.897.285 COP `#eeada95591` | 34.660.120 COP `#bed1994815` | 38.566.080 COP `#5221bb5cc8` |
| Mixto: 25 % hoy, resto en cuotas | 34.657.575 COP `#39ed6157d7` | 37.545.918 COP `#138495658a` | 34.693.494 COP `#92840b4032` | 37.806.044 COP `#576ef1ead9` | 34.628.171 COP `#63057e1a08` | 37.557.641 COP `#d7ae4d4a3e` |
| Mixto: 50 % hoy, resto en cuotas | 34.615.825 COP `#32b304f75a` | 36.541.387 COP `#461dca8bbb` | 34.639.771 COP `#42957a0d63` | 36.714.804 COP `#1e18d83bee` | 34.596.222 COP `#d2c9a9deab` | 36.549.202 COP `#81a955d172` |
| Mixto: 75 % hoy, resto en cuotas | 34.574.074 COP `#f7b3e55728` | 35.536.855 COP `#dbfd7218c7` | 34.586.047 COP `#e30f3c9412` | 35.623.564 COP `#6a7216f97b` | 34.564.273 COP `#8116a18801` | 35.540.763 COP `#ead6364a12` |

![Costo de cada estrategia](figs/pagos_multidivisa.png)

## El contrato a plazo

Su costo (36.146.410 COP `#08b81f3f93`) sale de primas **supuestas**, no de una cotización: la paridad de tasas pide la tasa
de cada país, que no está en los datos. Para usar este renglón hay que cambiar la prima por la de un banco.

Comparado con comprar hoy parece más caro, pero no es la misma cuenta: comprar hoy pide todo el dinero ahora, y el
contrato, dentro de 6 `#bc13666503` meses. Los dos cuestan lo mismo si el dinero guardado rinde exactamente la prima.

## Limitaciones

- No incluye el rendimiento del dinero mientras espera, comisiones, diferencial de compra y venta ni impuestos.
- La última cuota se compra el día del pago (118 `#9feb139b5a` días con dato): no hay margen para retrasos.
- Ningún método contiene un choque más grande que los ya vistos desde 2005-07-23.
- La compra en cuotas empieza dentro de un mes. En el caso de la compra de dólares la primera es hoy.

## Ficha de la corrida

- Corrida `489787d3dec5`; caso `pagos_multidivisa`; 10.000 trayectorias; semilla 20240501.
- Hash de datos `702649847be244ab38ac178e085a2cca1586b77cede3b332b0932db27faf7142`
- Hash de supuestos `7b97d15ca1fe51c2005eea5e74950d578f207132d7d69b46bef3599238480944`
- Hash de código `dbfcaa93294dede82ed75346d939679be1a6c8f592f703978fdde16d33d2d4ef`
- Hash de resultado `0ac1743c9a45c8e8fc1d8ff1ad2dd51b2fec768bce0f99b312ddf284f1580374`

## Apéndice: fuente y hash de cada cifra

| Cifra | Origen | Fuente / fórmula | Hash SHA-256 |
|---|---|---|---|
| `#e2fac5579f` | calculo | 100 × desvío del cambio logarítmico de la canasta hasta el día del pago, motor conjunto (principal) (bootstrap_est_filtrado), 10000 trayectorias, semilla 20240501, muestra desde 2005-07-23 | `e2fac5579f4308cc6747373e1ec9bcef5170858eedba9a124ab32a7735d57401` |
| `#12226ab314` | calculo | 100 × desvío del cambio logarítmico de la canasta hasta el día del pago, motor conjunto sin filtrar (sensibilidad) (bootstrap_est), 10000 trayectorias, semilla 20240501, muestra desde 2005-07-23 | `12226ab31432170e5935622cc9064beb3d4ac2530938e6c8a6bda3a5afb8a2fd` |
| `#939279c2ae` | calculo | 100 × desvío del cambio logarítmico de la canasta hasta el día del pago, ventanas históricas | `939279c2ae7f4d3ff3c586acec38e4eeb77ccf2d584c2ae8b9806203ed47a3b9` |
| `#8c785f3088` | calculo | 100 × fracción con costo > presupuesto, del costo con 0 % hoy y el resto en cuotas, motor conjunto (principal) (bootstrap_est_filtrado), 10000 trayectorias, semilla 20240501, muestra desde 2005-07-23 | `8c785f30883c15dce7c977d808c8552bdd8283407d41234adea02eb9d347134f` |
| `#e1b6463018` | calculo | 100 × fracción con costo > presupuesto, del costo con 0 % hoy y el resto en cuotas, motor conjunto sin filtrar (sensibilidad) (bootstrap_est), 10000 trayectorias, semilla 20240501, muestra desde 2005-07-23 | `e1b646301841d2ab222ec0c3f611d86dbb8425e3764318a184ec7a61cd0bb05e` |
| `#4fd4f0c020` | calculo | 100 × fracción con costo > presupuesto, del costo con 0 % hoy y el resto en cuotas, ventanas históricas | `4fd4f0c0205faa30759587c0da10527c681b4794358bd4b5e1ad4f967d8f9f73` |
| `#ec0f1f12d9` | calculo | 100 × fracción con costo > presupuesto, del costo con 25 % hoy y el resto en cuotas, motor conjunto (principal) (bootstrap_est_filtrado), 10000 trayectorias, semilla 20240501, muestra desde 2005-07-23 | `ec0f1f12d9659403042c0b28d525077a1ba67bd5287811b44f31eba4f6c0054d` |
| `#757a3d766d` | calculo | 100 × fracción con costo > presupuesto, del costo con 25 % hoy y el resto en cuotas, motor conjunto sin filtrar (sensibilidad) (bootstrap_est), 10000 trayectorias, semilla 20240501, muestra desde 2005-07-23 | `757a3d766deee02f0fe6f80966f5a82d1106f56a68a8ce6db702af3ca38db697` |
| `#e71e93860a` | calculo | 100 × fracción con costo > presupuesto, del costo con 25 % hoy y el resto en cuotas, ventanas históricas | `e71e93860a263d0693a5e9182c71b2018ad1d796a923aa819356863298273573` |
| `#9851412129` | calculo | 100 × fracción con costo > presupuesto, del costo con 50 % hoy y el resto en cuotas, motor conjunto (principal) (bootstrap_est_filtrado), 10000 trayectorias, semilla 20240501, muestra desde 2005-07-23 | `985141212966315d340d0e197a500b8856ad7330506018727458e4cd3b4311fb` |
| `#3805fe70e9` | calculo | 100 × fracción con costo > presupuesto, del costo con 50 % hoy y el resto en cuotas, motor conjunto sin filtrar (sensibilidad) (bootstrap_est), 10000 trayectorias, semilla 20240501, muestra desde 2005-07-23 | `3805fe70e9dc249092313af7700c3463d92e5f26ece817f1a6d9ba3e6aa62e8a` |
| `#dc041c1cb1` | calculo | 100 × fracción con costo > presupuesto, del costo con 50 % hoy y el resto en cuotas, ventanas históricas | `dc041c1cb126d52450df5464a5d101ebbe7c7f9becc3bc121aac00f6ee360636` |
| `#e49999d952` | calculo | 100 × fracción con costo > presupuesto, del costo con 75 % hoy y el resto en cuotas, motor conjunto (principal) (bootstrap_est_filtrado), 10000 trayectorias, semilla 20240501, muestra desde 2005-07-23 | `e49999d952c1ed8f511be869682279d620693849b5745cee7f431be09096fe84` |
| `#e24b6c53f5` | calculo | 100 × fracción con costo > presupuesto, del costo con 75 % hoy y el resto en cuotas, motor conjunto sin filtrar (sensibilidad) (bootstrap_est), 10000 trayectorias, semilla 20240501, muestra desde 2005-07-23 | `e24b6c53f5e750e644183e5aac98b907a697ae9f45a8441ea496368bdbf2f88d` |
| `#162c436772` | calculo | 100 × fracción con costo > presupuesto, del costo con 75 % hoy y el resto en cuotas, ventanas históricas | `162c436772569cf80d24e94c2838df0744cdf30fad9d518ed4a06df748c54ab3` |
| `#8f83e55e39` | calculo | cambio mediano del valor de la canasta hasta el día del pago, motor conjunto (principal) (bootstrap_est_filtrado), 10000 trayectorias, semilla 20240501, muestra desde 2005-07-23 | `8f83e55e3975d58cc0d52b6086eba1f2d2fa5840a28adb247e0a14532fdbbad9` |
| `#15d1248930` | calculo | cambio mediano del valor de la canasta hasta el día del pago, motor conjunto sin filtrar (sensibilidad) (bootstrap_est), 10000 trayectorias, semilla 20240501, muestra desde 2005-07-23 | `15d12489308beb8ebd27ff3a88579e404e02337a643b9b2438f54da9f2536834` |
| `#d1ebfbacda` | calculo | cambio mediano del valor de la canasta hasta el día del pago, ventanas históricas | `d1ebfbacdadafaf8dfd01c7eba2d78c507a85662f12cafff9497660d35a305a3` |
| `#492b1e1054` | calculo | costo cierto: 100 si supera el presupuesto, 0 si no | `492b1e1054e3b48c2a2862fc1474f249843384fb976c19597d096b358fa33b12` |
| `#da2ff2192c` | calculo | costo cierto: 100 si supera el presupuesto, 0 si no | `da2ff2192cb362c0d58160512c2240416049e3476224e91cc31dca13bf3044b3` |
| `#6ef1bf86da` | calculo | costo hoy × (1 + margen/100) | `6ef1bf86dac696f5b6cb85aad0258299ae5b7c52829d31090dd076a550ed2653` |
| `#9feb139b5a` | calculo | mediana de observaciones entre el inicio y la última compra | `9feb139b5a8e7dc43611595e7d23a0670b1236136c63ed8c9d0eb146a2e27c4d` |
| `#a61359ad21` | calculo | mediana del costo con 0 % hoy y el resto en cuotas, motor conjunto (principal) (bootstrap_est_filtrado), 10000 trayectorias, semilla 20240501, muestra desde 2005-07-23 | `a61359ad21a43deda823fb73bb70d034c5246b9e36dca801938eae37a8b20a7a` |
| `#bed1994815` | calculo | mediana del costo con 0 % hoy y el resto en cuotas, motor conjunto sin filtrar (sensibilidad) (bootstrap_est), 10000 trayectorias, semilla 20240501, muestra desde 2005-07-23 | `bed1994815c7162b4b3945598c37413f44a95f9d2cfb1b897c389b1a9f5c7e11` |
| `#e13a605425` | calculo | mediana del costo con 0 % hoy y el resto en cuotas, ventanas históricas | `e13a605425550cc023f3e017c171c6e5d0ab8118f24179b53f1f42e6fabea998` |
| `#92840b4032` | calculo | mediana del costo con 25 % hoy y el resto en cuotas, motor conjunto (principal) (bootstrap_est_filtrado), 10000 trayectorias, semilla 20240501, muestra desde 2005-07-23 | `92840b40322a5ed4290e150bea22b9a6d1e4bb86c7f18afc9b07841e51df87dc` |
| `#63057e1a08` | calculo | mediana del costo con 25 % hoy y el resto en cuotas, motor conjunto sin filtrar (sensibilidad) (bootstrap_est), 10000 trayectorias, semilla 20240501, muestra desde 2005-07-23 | `63057e1a089fdd3d2d9f747f9e062249c70951441987fb8f6d411d6aeeea0437` |
| `#39ed6157d7` | calculo | mediana del costo con 25 % hoy y el resto en cuotas, ventanas históricas | `39ed6157d77ecd8098ef55fa46874bdeb44fe713fa7f519b26abfdb9cb9ab67c` |
| `#42957a0d63` | calculo | mediana del costo con 50 % hoy y el resto en cuotas, motor conjunto (principal) (bootstrap_est_filtrado), 10000 trayectorias, semilla 20240501, muestra desde 2005-07-23 | `42957a0d63fa8937a8d658e2dc2eba21c35c68108e6f556d62ea9267d8a81a2a` |
| `#d2c9a9deab` | calculo | mediana del costo con 50 % hoy y el resto en cuotas, motor conjunto sin filtrar (sensibilidad) (bootstrap_est), 10000 trayectorias, semilla 20240501, muestra desde 2005-07-23 | `d2c9a9deab1058e0e7114910370d0a2c156a570b529ef98ebe37a25a6d73ae57` |
| `#32b304f75a` | calculo | mediana del costo con 50 % hoy y el resto en cuotas, ventanas históricas | `32b304f75ac75387cb9288e4322dcca98403e1608bf96b33d028dea2f264ec64` |
| `#e30f3c9412` | calculo | mediana del costo con 75 % hoy y el resto en cuotas, motor conjunto (principal) (bootstrap_est_filtrado), 10000 trayectorias, semilla 20240501, muestra desde 2005-07-23 | `e30f3c94123d25a614ca98e7ab418253245adf857779adc93012e3f64c384098` |
| `#8116a18801` | calculo | mediana del costo con 75 % hoy y el resto en cuotas, motor conjunto sin filtrar (sensibilidad) (bootstrap_est), 10000 trayectorias, semilla 20240501, muestra desde 2005-07-23 | `8116a188019199b33b83c9c74c92ca3b11382ed0104815d81e74e54b29af4a37` |
| `#f7b3e55728` | calculo | mediana del costo con 75 % hoy y el resto en cuotas, ventanas históricas | `f7b3e557282830268b859f99d736f0d5f6a812532ab8a690ed3d16b334d9f8d9` |
| `#bbf718e397` | calculo | meses cubiertos / meses del plan (sin traslape) | `bbf718e39772d97c49b130a8ce922f02324701211b03dab00b6b18dbce2a6e47` |
| `#1e9c5dcffc` | calculo | monto × nivel de hoy | `1e9c5dcffcbc385b249218fe5ce82720f129f1868497f3a8442db6e96852c845` |
| `#06e890b247` | calculo | monto × nivel de hoy | `06e890b247dfcdef85e925832da487c34e9d2a3b1877b7e274e30180f0c392e8` |
| `#af4f3bddd2` | calculo | monto × nivel de hoy | `af4f3bddd2e0f61754a76125230982be9e9b50af7568d79559d876ed78c5323d` |
| `#eeada95591` | calculo | percentil 95 del costo con 0 % hoy y el resto en cuotas, motor conjunto (principal) (bootstrap_est_filtrado), 10000 trayectorias, semilla 20240501, muestra desde 2005-07-23 | `eeada9559110097528aaebadb06e4fec067585448049adc4c8d6d7ea012efb2d` |
| `#5221bb5cc8` | calculo | percentil 95 del costo con 0 % hoy y el resto en cuotas, motor conjunto sin filtrar (sensibilidad) (bootstrap_est), 10000 trayectorias, semilla 20240501, muestra desde 2005-07-23 | `5221bb5cc8713b9bd3f092eeed4d279726d3e8debe48234d9f9cf6b9345b8c7b` |
| `#071a54c828` | calculo | percentil 95 del costo con 0 % hoy y el resto en cuotas, ventanas históricas | `071a54c828871f942fc0fb1ede7856be0d99914cc8da7f0de85bcee6daf51ab5` |
| `#576ef1ead9` | calculo | percentil 95 del costo con 25 % hoy y el resto en cuotas, motor conjunto (principal) (bootstrap_est_filtrado), 10000 trayectorias, semilla 20240501, muestra desde 2005-07-23 | `576ef1ead999656bb130fd8453de0a51597ba4ad9758bb06d0ed6b4ed75a41ce` |
| `#d7ae4d4a3e` | calculo | percentil 95 del costo con 25 % hoy y el resto en cuotas, motor conjunto sin filtrar (sensibilidad) (bootstrap_est), 10000 trayectorias, semilla 20240501, muestra desde 2005-07-23 | `d7ae4d4a3ecffcca9a2b089b00c2364673f71a2bd7f76f09f55c53b0554827b9` |
| `#138495658a` | calculo | percentil 95 del costo con 25 % hoy y el resto en cuotas, ventanas históricas | `138495658ae2281b0e702440324b7076f45475024fd5cb9c4962dbfac9265e62` |
| `#1e18d83bee` | calculo | percentil 95 del costo con 50 % hoy y el resto en cuotas, motor conjunto (principal) (bootstrap_est_filtrado), 10000 trayectorias, semilla 20240501, muestra desde 2005-07-23 | `1e18d83bee561c014918ec2971b8579b2c8b49e02aad60193b42364cc543e313` |
| `#81a955d172` | calculo | percentil 95 del costo con 50 % hoy y el resto en cuotas, motor conjunto sin filtrar (sensibilidad) (bootstrap_est), 10000 trayectorias, semilla 20240501, muestra desde 2005-07-23 | `81a955d172833b961eb8084aef7860d847c7155b2171c65fa2587be3e9bfa289` |
| `#461dca8bbb` | calculo | percentil 95 del costo con 50 % hoy y el resto en cuotas, ventanas históricas | `461dca8bbb0e7b0ddc2192157e078f155d361e86cc2f76e167c43a973bb8dd25` |
| `#6a7216f97b` | calculo | percentil 95 del costo con 75 % hoy y el resto en cuotas, motor conjunto (principal) (bootstrap_est_filtrado), 10000 trayectorias, semilla 20240501, muestra desde 2005-07-23 | `6a7216f97b599a4f7ce1e8be1a7c425791ee54e496701e9690afe35c08705f88` |
| `#ead6364a12` | calculo | percentil 95 del costo con 75 % hoy y el resto en cuotas, motor conjunto sin filtrar (sensibilidad) (bootstrap_est), 10000 trayectorias, semilla 20240501, muestra desde 2005-07-23 | `ead6364a12e3bcb0eeb7439e911f0097e6d4d3959f1f0549a8ced91fd6578413` |
| `#dbfd7218c7` | calculo | percentil 95 del costo con 75 % hoy y el resto en cuotas, ventanas históricas | `dbfd7218c793311c84e36213e4162f28a53fd2841c5f7fe685741e01a536189c` |
| `#7f724d6656` | calculo | Σ monto × nivel de hoy | `7f724d6656a2c65f8d0bae8b53e23e31fa615ad335912b5821f291837ebac534` |
| `#08b81f3f93` | calculo | Σ monto × nivel de hoy × (1 + prima/100)^(meses/12) | `08b81f3f93a74a001fb32773c9e735e5682a346de6230f8df84f7269a686ec22` |
| `#fb6545be90` | dato | processed/divisas.csv#divisa=CNY;fecha=2026-11-14;columna=cop_por_unidad | `fb6545be90f8a33c3533c728a5a4bc66b7329a8d98ed00bb7c284516f123d294` |
| `#581820b734` | dato | processed/divisas.csv#divisa=EUR;fecha=2026-11-14;columna=cop_por_unidad | `581820b734514e36a0dda1d4d1cff6127ee9e516a7e300d819cdd7315ffe902e` |
| `#ae48bd1de2` | dato | processed/divisas.csv#divisa=USD;fecha=2026-11-14;columna=cop_por_unidad | `ae48bd1de2302a66f4fd5c2d22851fc11db163021c10b1423b464499a0624e6d` |
| `#24d6acf954` | dato | processed/divisas.csv#fechas comunes de EUR, CNY, USD desde 2005-07-23 | `24d6acf9541811208ceb158011b2bed0c2197f5be7dd7681f98cfdc99be21c4b` |
| `#aeda36a806` | dato | respaldo/prueba_multidivisa.json#canasta;variante=filtrada;h=21;campo=cobertura | `aeda36a8065dbe86012ee1c3f345c1a39bea0f18b0b4146c21adb81b94da09e0` |
| `#ad62b3728b` | dato | respaldo/prueba_multidivisa.json#canasta;variante=filtrada;h=21;campo=ic_inf | `ad62b3728b91450dab9c252c12574164856d39c2d60b4c2eba4e85eb423277a5` |
| `#bdc00960e0` | dato | respaldo/prueba_multidivisa.json#canasta;variante=filtrada;h=21;campo=ic_sup | `bdc00960e0a18fd5cc5d1d00291c1f874ec41a836eefdf4d8fd707ec54c5c695` |
| `#53beca609b` | dato | respaldo/prueba_multidivisa.json#canasta;variante=filtrada;h=21;campo=n_efectivo | `53beca609b238fdc0bfc3c7ce74f2c47f5d822ded75194ddc3ae8445bfccacde` |
| `#56b5d97126` | dato | respaldo/prueba_multidivisa.json#canasta;variante=filtrada;h=63;campo=cobertura | `56b5d97126404dc957a7e6b63d2504a1f958df51ef67b20448c8504bd48bb401` |
| `#d8ad429529` | dato | respaldo/prueba_multidivisa.json#canasta;variante=filtrada;h=63;campo=ic_inf | `d8ad42952999d31e8ad9d498862e03a9283173c10a306687f2539958132266fd` |
| `#96474c25b4` | dato | respaldo/prueba_multidivisa.json#canasta;variante=filtrada;h=63;campo=ic_sup | `96474c25b4897bccad5e5d3daf9f53daf19cc90a3d30b4b0929e4a8cfdcba31e` |
| `#d353574bcf` | dato | respaldo/prueba_multidivisa.json#canasta;variante=filtrada;h=63;campo=n_efectivo | `d353574bcf35d4cfaabbcb3daf40dcc394ab4fb95b6e321b6bf9241c308724f1` |
| `#bc13666503` | supuesto | pagos.meses@v1 | `bc136665033abf7f8240f7d2beb7932d6e11b198367085a964d42470e089b1c5` |
| `#05b74428c5` | supuesto | pagos.monto.cny@v1 | `05b74428c5feb9a0ca0b37e4e11c5c79752511420954ec853babe26d5f7b9f72` |
| `#b4b7248c97` | supuesto | pagos.monto.eur@v1 | `b4b7248c97ec7ee47a4f59a15c11a266be0b94f1900519eea3c0a9aa54f25e35` |
| `#577871260e` | supuesto | pagos.monto.usd@v1 | `577871260ec44c69d0fc6f6b703ea75d87fe469c855082b5c1ef8da2668b76bb` |
| `#56d45c32ce` | supuesto | pagos.presupuesto_margen_pct@v1 | `56d45c32ce87649797dd033829322a4ce873f052e7f3186232a60f6f5dac3def` |
| `#23c4e61940` | supuesto | pagos.prima_forward.cny@v1 | `23c4e61940a5c458caa8b3fee888ab4a5317ae09826467d1157aedab998345bb` |
| `#818f95ffd5` | supuesto | pagos.prima_forward.eur@v1 | `818f95ffd534fbea32ffa2719d680b32042f478150b1c2c0db1207e85d3c0dd7` |
| `#e7824c161c` | supuesto | pagos.prima_forward.usd@v1 | `e7824c161ccd7949c51e870d0c13994ff505a34ee8328388d4f56491281a958f` |
| `#47a1718503` | supuesto | pagos.tolerancia_pct@v1 | `47a1718503ff5f841ef01ada97fddffa0f13a91cfa58b7267b1c5ddd1997128b` |
