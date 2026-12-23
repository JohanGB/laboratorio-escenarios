# Semáforo de evidencia (Vektor FX, M4)

No es asesoría financiera; los rangos describen incertidumbre estadística, no promesas.

Generado por `python -m laboratorio.motor evidencia`. El estado de cada casilla se calcula de los respaldos de las dos pruebas prerregistradas; ninguno se escribe a mano.

| Estado | Qué significa | Qué se muestra |
|---|---|---|
| ● Respaldado | Su hipótesis confirmatoria pasó con Holm | Mediana y rango del 5 % al 95 % |
| ◐ Descriptivo | Se midió la cobertura, sin confirmatoria aprobada o con menos de 30 ventanas independientes | Solo el rango |
| ○ Sin respaldo fuera de muestra | No se evaluó | Solo el rango, con esta etiqueta |

## Divisa por horizonte (días hábiles)

| Divisa | 1 | 5 | 21 | 63 | 126 | 252 |
|---|---|---|---|---|---|---|
| USD/COP | ● Respaldado | ◐ Descriptivo | ◐ Descriptivo | ◐ Descriptivo | ◐ Descriptivo | ◐ Descriptivo |
| BRL/COP | ● Respaldado | ◐ Descriptivo | ◐ Descriptivo | ◐ Descriptivo | ◐ Descriptivo | ◐ Descriptivo |
| CHF/COP | ● Respaldado | ◐ Descriptivo | ◐ Descriptivo | ◐ Descriptivo | ◐ Descriptivo | ◐ Descriptivo |
| CNY/COP | ● Respaldado | ◐ Descriptivo | ◐ Descriptivo | ◐ Descriptivo | ◐ Descriptivo | ◐ Descriptivo |
| EUR/COP | ● Respaldado | ◐ Descriptivo | ◐ Descriptivo | ◐ Descriptivo | ◐ Descriptivo | ◐ Descriptivo |
| JPY/COP | ● Respaldado | ◐ Descriptivo | ◐ Descriptivo | ◐ Descriptivo | ◐ Descriptivo | ◐ Descriptivo |
| MXN/COP | ◐ Descriptivo | ◐ Descriptivo | ◐ Descriptivo | ◐ Descriptivo | ◐ Descriptivo | ◐ Descriptivo |

Hay 6 casillas respaldadas de 42, en estos horizontes: 1 (días hábiles). «Respaldado» solo dice que el error promedio del modelo fue menor que el de una línea base simple (entre 0,9 % y 2,3 % menor). No dice nada de las colas ni de que el pronóstico sirva para ganar dinero.

## Detalle

| Divisa | Días | Estado | Por qué | CRPS/base | p (Holm) | Cobertura del rango del 95 % | Ventanas independientes |
|---|---|---|---|---|---|---|---|
| USD | 1 | ● Respaldado | hipótesis confirmatoria aprobada con Holm | 0,977 `#bb93554f65` | 0,001 `#52d718f3fa` | 0,950 `#596a548a9f` (0,94 `#198851817d` a 0,96 `#3e92478beb`) | 1.564 `#8ed4be09f0` |
| USD | 5 | ◐ Descriptivo | confirmatoria no aprobada | 0,994 `#c55eb4b3d8` | 0,493 `#73f6e8687a` | 0,961 `#c0b3c4334d` (0,93 `#30d92cf8a8` a 0,98 `#c45bb97908`) | 313 `#b8217f3347` |
| USD | 21 | ◐ Descriptivo | confirmatoria no aprobada | 0,983 `#9f9605e11f` | 0,493 `#445fc2e928` | 0,968 `#451f44766a` (0,91 `#0ba52be6fb` a 1,00 `#1937c307f3`) | 74 `#95595e43a8` |
| USD | 63 | ◐ Descriptivo | confirmatoria no aprobada; solo 25 ventanas independientes | 0,995 `#1387bf3af9` | 0,493 `#ab4f595e91` | 0,960 `#b470e9eb43` (0,80 `#74e483b946` a 1,00 `#3a25050041`) | 25 `#333f1fc8fe` |
| USD | 126 | ◐ Descriptivo | sin prueba confirmatoria; solo 11 ventanas independientes | — | — | 0,992 `#261271976a` (0,72 `#d056fc2c27` a 1,00 `#6885c4bc5a`) | 11 `#0954cae6d6` |
| USD | 252 | ◐ Descriptivo | sin prueba confirmatoria; solo 5 ventanas independientes | — | — | 0,932 `#e21c878bd1` (0,48 `#a77aa68fca` a 1,00 `#e03cb1472f`) | 5 `#f549e20b8c` |
| BRL | 1 | ● Respaldado | hipótesis confirmatoria aprobada con Holm | 0,991 `#9e938cc294` | 0,045 `#521b030f9c` | 0,949 `#f7853b2053` (0,94 `#15e910c6ab` a 0,96 `#c04f7b10f4`) | 1.557 `#8a660925fe` |
| BRL | 5 | ◐ Descriptivo | sin prueba confirmatoria | — | — | 0,956 `#4d63ae44bc` (0,93 `#b46e5d9f93` a 0,98 `#577010a97a`) | 311 `#5b1027aee4` |
| BRL | 21 | ◐ Descriptivo | sin prueba confirmatoria | — | — | 0,981 `#8dae8442c6` (0,93 `#01bb3e913b` a 1,00 `#cca60bab1c`) | 74 `#e3d34351b2` |
| BRL | 63 | ◐ Descriptivo | sin prueba confirmatoria; solo 25 ventanas independientes | — | — | 0,980 `#4c9c520f92` (0,86 `#743089cf51` a 1,00 `#80e91fa5f8`) | 25 `#d57dd88fad` |
| BRL | 126 | ◐ Descriptivo | sin prueba confirmatoria; solo 11 ventanas independientes | — | — | 1,000 `#3ac77ade3e` (0,72 `#30ff8495ea` a 1,00 `#e0e1a35829`) | 11 `#6efb9af355` |
| BRL | 252 | ◐ Descriptivo | sin prueba confirmatoria; solo 5 ventanas independientes | — | — | 0,996 `#f5de36c4f5` (0,48 `#c31687379a` a 1,00 `#b308b418b5`) | 5 `#b65b4e8bca` |
| CHF | 1 | ● Respaldado | hipótesis confirmatoria aprobada con Holm | 0,988 `#b70a8b7eea` | 0,045 `#a5362d4604` | 0,950 `#9c761301e2` (0,94 `#8a86235d27` a 0,96 `#b3a5787da5`) | 1.557 `#7da8e38ea3` |
| CHF | 5 | ◐ Descriptivo | sin prueba confirmatoria | — | — | 0,949 `#58c57ebc59` (0,92 `#5663a33c91` a 0,97 `#16d8b44846`) | 311 `#877807b63f` |
| CHF | 21 | ◐ Descriptivo | sin prueba confirmatoria | — | — | 0,929 `#b75edb28bc` (0,85 `#e65df2c723` a 0,98 `#2195d2ed5e`) | 74 `#c0a1099c1e` |
| CHF | 63 | ◐ Descriptivo | sin prueba confirmatoria; solo 25 ventanas independientes | — | — | 0,954 `#09b870abfa` (0,80 `#1b522c1843` a 1,00 `#86c0b46a3d`) | 25 `#1157fdd6f2` |
| CHF | 126 | ◐ Descriptivo | sin prueba confirmatoria; solo 11 ventanas independientes | — | — | 1,000 `#70ac0926a7` (0,72 `#4a85f320a2` a 1,00 `#ebfe41200d`) | 11 `#d968c86a80` |
| CHF | 252 | ◐ Descriptivo | sin prueba confirmatoria; solo 5 ventanas independientes | — | — | 0,942 `#6d46af4858` (0,48 `#4a9d89f991` a 1,00 `#5868e5fdfc`) | 5 `#e8f8e9f2a7` |
| CNY | 1 | ● Respaldado | hipótesis confirmatoria aprobada con Holm | 0,979 `#ebeeb84141` | 0,001 `#ec48bac4e6` | 0,952 `#b58cebe162` (0,94 `#6796aeb69a` a 0,96 `#0e3e79cbd4`) | 1.557 `#68c08cde8c` |
| CNY | 5 | ◐ Descriptivo | sin prueba confirmatoria | — | — | 0,958 `#acda036e16` (0,93 `#bb980b7ee9` a 0,98 `#d29ea69aa0`) | 311 `#6d3628e410` |
| CNY | 21 | ◐ Descriptivo | sin prueba confirmatoria | — | — | 0,953 `#a9931f8687` (0,89 `#e806073681` a 0,99 `#87f8aa8ce2`) | 74 `#ee268d4da1` |
| CNY | 63 | ◐ Descriptivo | sin prueba confirmatoria; solo 25 ventanas independientes | — | — | 0,952 `#a2aa276c76` (0,80 `#0beb37fb1a` a 1,00 `#0d02b48f8d`) | 25 `#2982e501b7` |
| CNY | 126 | ◐ Descriptivo | sin prueba confirmatoria; solo 11 ventanas independientes | — | — | 0,968 `#99ad24cd0a` (0,72 `#045336496d` a 1,00 `#369bf27a28`) | 11 `#957272a58f` |
| CNY | 252 | ◐ Descriptivo | sin prueba confirmatoria; solo 5 ventanas independientes | — | — | 1,000 `#03501a9a41` (0,48 `#1ab0ac7ac5` a 1,00 `#13ed089498`) | 5 `#68e3fe19d9` |
| EUR | 1 | ● Respaldado | hipótesis confirmatoria aprobada con Holm | 0,987 `#6ab07ee46f` | 0,045 `#73ef422895` | 0,949 `#a9a4a4becb` (0,94 `#0cfce990a4` a 0,96 `#d646e94b38`) | 1.557 `#b2b6d9503d` |
| EUR | 5 | ◐ Descriptivo | sin prueba confirmatoria | — | — | 0,947 `#6499316f11` (0,91 `#2e4f8ca540` a 0,97 `#0eb3548335`) | 311 `#ca8590e694` |
| EUR | 21 | ◐ Descriptivo | sin prueba confirmatoria | — | — | 0,945 `#e7eaa6a1f4` (0,87 `#f245bc4015` a 0,99 `#27f39b90f0`) | 74 `#979084ceee` |
| EUR | 63 | ◐ Descriptivo | sin prueba confirmatoria; solo 25 ventanas independientes | — | — | 0,956 `#34a1bed5eb` (0,80 `#d6cd63eda9` a 1,00 `#d92544d94c`) | 25 `#2c026709d9` |
| EUR | 126 | ◐ Descriptivo | sin prueba confirmatoria; solo 11 ventanas independientes | — | — | 0,998 `#09ca3ed581` (0,72 `#5c063a7917` a 1,00 `#d6d5c29c7f`) | 11 `#d57e39d84f` |
| EUR | 252 | ◐ Descriptivo | sin prueba confirmatoria; solo 5 ventanas independientes | — | — | 0,954 `#34c06f4146` (0,48 `#88b86cc8ea` a 1,00 `#8717aa5859`) | 5 `#aee0f089e4` |
| JPY | 1 | ● Respaldado | hipótesis confirmatoria aprobada con Holm | 0,988 `#28cfa26af9` | 0,045 `#8ef56ad9c9` | 0,952 `#16072f48ca` (0,94 `#782bbc0688` a 0,96 `#09ab4544c5`) | 1.557 `#86680b749d` |
| JPY | 5 | ◐ Descriptivo | sin prueba confirmatoria | — | — | 0,944 `#0b705d8340` (0,91 `#3a74c459ea` a 0,97 `#49317211b9`) | 311 `#e612cc5a19` |
| JPY | 21 | ◐ Descriptivo | sin prueba confirmatoria | — | — | 0,938 `#9d102e3fc2` (0,85 `#4d1d7e6c7e` a 0,98 `#52a505f68a`) | 74 `#3209822562` |
| JPY | 63 | ◐ Descriptivo | sin prueba confirmatoria; solo 25 ventanas independientes | — | — | 0,916 `#a67e73ab45` (0,74 `#d3f9c24521` a 0,99 `#cf915415b7`) | 25 `#5b36a64f37` |
| JPY | 126 | ◐ Descriptivo | sin prueba confirmatoria; solo 11 ventanas independientes | — | — | 0,944 `#14e2d6fb29` (0,59 `#f8d92a2abb` a 1,00 `#a933cd677f`) | 11 `#4aab3b5d54` |
| JPY | 252 | ◐ Descriptivo | sin prueba confirmatoria; solo 5 ventanas independientes | — | — | 0,873 `#09642c6680` (0,28 `#5bf939cbdd` a 0,99 `#41bedd655a`) | 5 `#b2170084cb` |
| MXN | 1 | ◐ Descriptivo | confirmatoria no aprobada | 0,993 `#6171ee3dbd` | 0,088 `#7939df3238` | 0,954 `#1f9b3d57b2` (0,94 `#dae562b815` a 0,96 `#be0d3949d8`) | 1.557 `#148c107a8e` |
| MXN | 5 | ◐ Descriptivo | sin prueba confirmatoria | — | — | 0,960 `#16a1c1dfb9` (0,93 `#678111f4ab` a 0,98 `#450f0eb971`) | 311 `#9356ea7e7b` |
| MXN | 21 | ◐ Descriptivo | sin prueba confirmatoria | — | — | 0,970 `#289aec231d` (0,91 `#5f0c2494ed` a 1,00 `#7ed2812600`) | 74 `#aab0401470` |
| MXN | 63 | ◐ Descriptivo | sin prueba confirmatoria; solo 25 ventanas independientes | — | — | 0,992 `#946e54ef54` (0,86 `#3a74dbdfc6` a 1,00 `#a558c878ea`) | 25 `#77d5b0fc3e` |
| MXN | 126 | ◐ Descriptivo | sin prueba confirmatoria; solo 11 ventanas independientes | — | — | 0,990 `#4a48b34c70` (0,72 `#d33ece045a` a 1,00 `#f4cd594006`) | 11 `#b9a87da9ac` |
| MXN | 252 | ◐ Descriptivo | sin prueba confirmatoria; solo 5 ventanas independientes | — | — | 0,996 `#14e1e16e95` (0,48 `#50f72eadef` a 1,00 `#0b529c1705`) | 5 `#265e9b0736` |

La cobertura es la del motor de escenarios (`bootstrap_est_filtrado`), no la del modelo de la confirmatoria.

## Pronósticos del sello del 2026-12-21

Pesos por unidad de la divisa. La mediana aparece solo en las casillas respaldadas. Son los cuantiles ya sellados en `pronosticos/2026-12-21.json`; aquí no se vuelve a pronosticar.

| Divisa | Último valor | Días | Estado | Mediana | Rango del 5 % al 95 % | Modelo |
|---|---|---|---|---|---|---|
| USD | 3.405,82 `#a4a26ae3d4` (2026-12-22) | 1 | ● Respaldado | 3.399,02 `#2a51589b86` | 3.350,92 `#7918dd873a` a 3.452,36 `#9a03216512` | `lightgbm_cuantiles` |
| USD | 3.405,82 `#a4a26ae3d4` (2026-12-22) | 5 | ◐ Descriptivo | no se muestra | 3.259,32 `#f083554e71` a 3.583,88 `#765b988a41` | `bootstrap_est_filtrado` |
| USD | 3.405,82 `#a4a26ae3d4` (2026-12-22) | 21 | ◐ Descriptivo | no se muestra | 3.122,76 `#b32dd122b7` a 3.810,38 `#f9b6ff94c5` | `bootstrap_est_filtrado` |
| USD | 3.405,82 `#a4a26ae3d4` (2026-12-22) | 63 | ◐ Descriptivo | no se muestra | 2.979,39 `#bc09c173a9` a 4.203,15 `#d11db62680` | `bootstrap_est_filtrado` |
| USD | 3.405,82 `#a4a26ae3d4` (2026-12-22) | 252 | ◐ Descriptivo | no se muestra | 2.820,44 `#1de45079f5` a 5.143,31 `#3c65f91530` | `bootstrap_est_filtrado` |
| BRL | 607,80 `#cdb96d09c9` (2026-12-19) | 1 | ● Respaldado | 607,21 `#96e22fdd77` | 597,48 `#4cd4f0bdd2` a 618,12 `#789f956271` | `lightgbm_cuantiles` |
| BRL | 607,80 `#cdb96d09c9` (2026-12-19) | 5 | ◐ Descriptivo | no se muestra | 580,48 `#abbd31a28d` a 636,40 `#637c6b8a23` | `bootstrap_est_filtrado` |
| BRL | 607,80 `#cdb96d09c9` (2026-12-19) | 21 | ◐ Descriptivo | no se muestra | 552,41 `#54d40cfd69` a 663,68 `#09a22f0ca1` | `bootstrap_est_filtrado` |
| BRL | 607,80 `#cdb96d09c9` (2026-12-19) | 63 | ◐ Descriptivo | no se muestra | 517,29 `#a0474df757` a 704,66 `#d4f603f6eb` | `bootstrap_est_filtrado` |
| BRL | 607,80 `#cdb96d09c9` (2026-12-19) | 252 | ◐ Descriptivo | no se muestra | 442,94 `#ddf638e7e4` a 801,17 `#0073d8808a` | `bootstrap_est_filtrado` |
| CHF | 3.968,32 `#50aae5bb97` (2026-12-19) | 1 | ● Respaldado | 3.966,13 `#4c210cb2ac` | 3.903,07 `#5872bb97b1` a 4.033,41 `#d60a430553` | `lightgbm_cuantiles` |
| CHF | 3.968,32 `#50aae5bb97` (2026-12-19) | 5 | ◐ Descriptivo | no se muestra | 3.788,52 `#4ad82c8ea7` a 4.176,36 `#890658d29c` | `bootstrap_est_filtrado` |
| CHF | 3.968,32 `#50aae5bb97` (2026-12-19) | 21 | ◐ Descriptivo | no se muestra | 3.632,83 `#257006b166` a 4.445,45 `#6567f5d49d` | `bootstrap_est_filtrado` |
| CHF | 3.968,32 `#50aae5bb97` (2026-12-19) | 63 | ◐ Descriptivo | no se muestra | 3.478,61 `#8f403e9e6e` a 4.783,03 `#0cf3001b13` | `bootstrap_est_filtrado` |
| CHF | 3.968,32 `#50aae5bb97` (2026-12-19) | 252 | ◐ Descriptivo | no se muestra | 3.248,93 `#30e682bf5d` a 5.732,38 `#7eeb1e1efd` | `bootstrap_est_filtrado` |
| CNY | 514,05 `#f7fabf29df` (2026-12-19) | 1 | ● Respaldado | 513,56 `#002cd342ce` | 507,05 `#1431ef5d1d` a 521,37 `#6345eebd79` | `lightgbm_cuantiles` |
| CNY | 514,05 `#f7fabf29df` (2026-12-19) | 5 | ◐ Descriptivo | no se muestra | 494,69 `#90c3c7b8af` a 539,90 `#34a249a0e5` | `bootstrap_est_filtrado` |
| CNY | 514,05 `#f7fabf29df` (2026-12-19) | 21 | ◐ Descriptivo | no se muestra | 477,12 `#cdb55d0f40` a 568,05 `#ea8c4b7821` | `bootstrap_est_filtrado` |
| CNY | 514,05 `#f7fabf29df` (2026-12-19) | 63 | ◐ Descriptivo | no se muestra | 457,66 `#e40df64001` a 612,37 `#dffaf1412d` | `bootstrap_est_filtrado` |
| CNY | 514,05 `#f7fabf29df` (2026-12-19) | 252 | ◐ Descriptivo | no se muestra | 414,86 `#24cc431f69` a 756,14 `#93d8da4471` | `bootstrap_est_filtrado` |
| EUR | 3.684,48 `#9e266c5caf` (2026-12-19) | 1 | ● Respaldado | 3.682,41 `#c7161c9506` | 3.621,68 `#6c426767b7` a 3.737,89 `#e3f174b9b1` | `lightgbm_cuantiles` |
| EUR | 3.684,48 `#9e266c5caf` (2026-12-19) | 5 | ◐ Descriptivo | no se muestra | 3.519,53 `#c864c5348b` a 3.863,80 `#d02d1d8c2e` | `bootstrap_est_filtrado` |
| EUR | 3.684,48 `#9e266c5caf` (2026-12-19) | 21 | ◐ Descriptivo | no se muestra | 3.373,28 `#8c43ed11b6` a 4.066,39 `#ddea367a10` | `bootstrap_est_filtrado` |
| EUR | 3.684,48 `#9e266c5caf` (2026-12-19) | 63 | ◐ Descriptivo | no se muestra | 3.220,24 `#288a1a975d` a 4.326,84 `#0b4c6d0777` | `bootstrap_est_filtrado` |
| EUR | 3.684,48 `#9e266c5caf` (2026-12-19) | 252 | ◐ Descriptivo | no se muestra | 2.928,23 `#1f68b79fc5` a 4.987,27 `#06856abc49` | `bootstrap_est_filtrado` |
| JPY | 21,31 `#b3436e3369` (2026-12-19) | 1 | ● Respaldado | 21,28 `#41a8f38d9f` | 20,98 `#7795482df3` a 21,62 `#30b666cdea` | `lightgbm_cuantiles` |
| JPY | 21,31 `#b3436e3369` (2026-12-19) | 5 | ◐ Descriptivo | no se muestra | 20,43 `#799e1b7f5f` a 22,36 `#dcb1d8a2bd` | `bootstrap_est_filtrado` |
| JPY | 21,31 `#b3436e3369` (2026-12-19) | 21 | ◐ Descriptivo | no se muestra | 19,58 `#b3029b3a72` a 23,65 `#e201d28dfb` | `bootstrap_est_filtrado` |
| JPY | 21,31 `#b3436e3369` (2026-12-19) | 63 | ◐ Descriptivo | no se muestra | 18,58 `#0329647b90` a 25,40 `#306871683f` | `bootstrap_est_filtrado` |
| JPY | 21,31 `#b3436e3369` (2026-12-19) | 252 | ◐ Descriptivo | no se muestra | 16,86 `#230b2b47a4` a 29,90 `#e8809e3587` | `bootstrap_est_filtrado` |
| MXN | 171,73 `#970bb78bb1` (2026-12-19) | 1 | ◐ Descriptivo | no se muestra | 168,97 `#041ac553be` a 174,23 `#aebbe0ad9c` | `lightgbm_cuantiles` |
| MXN | 171,73 `#970bb78bb1` (2026-12-19) | 5 | ◐ Descriptivo | no se muestra | 165,05 `#b6a02dcbff` a 178,28 `#61a0b706c5` | `bootstrap_est_filtrado` |
| MXN | 171,73 `#970bb78bb1` (2026-12-19) | 21 | ◐ Descriptivo | no se muestra | 158,73 `#8e83c2892b` a 186,29 `#bfd31d87b5` | `bootstrap_est_filtrado` |
| MXN | 171,73 `#970bb78bb1` (2026-12-19) | 63 | ◐ Descriptivo | no se muestra | 148,22 `#ac1f96331f` a 197,49 `#793542dec0` | `bootstrap_est_filtrado` |
| MXN | 171,73 `#970bb78bb1` (2026-12-19) | 252 | ◐ Descriptivo | no se muestra | 124,44 `#2c70913362` a 227,27 `#08ed1bc3d7` | `bootstrap_est_filtrado` |

## Apéndice: fuentes y hashes

| Cifra | Origen | Fuente / fórmula | Hash SHA-256 |
|---|---|---|---|
| `#2a51589b86` | calculo | nivel_cop × exp(cuantil) | `2a51589b86eb7a20a5fefc8fcf32f0e240094038ff73b78c4924274d0023b81d` |
| `#7918dd873a` | calculo | nivel_cop × exp(cuantil) | `7918dd873a28dc8817e1efbf07dd4ec04fe416cb2197e120022601c6a3e0fac2` |
| `#9a03216512` | calculo | nivel_cop × exp(cuantil) | `9a03216512ff34e21614e5e4ec75cfd41a473e97968578b9776750fc1b5bf7df` |
| `#f083554e71` | calculo | nivel_cop × exp(cuantil) | `f083554e7179cc07f7c3b2496f766a592b5507b474a5ff9c0520ca46157cf2fc` |
| `#765b988a41` | calculo | nivel_cop × exp(cuantil) | `765b988a413cff15a9b3bc6602dac364e858e73ce38b55becb9eddb9acba89bb` |
| `#b32dd122b7` | calculo | nivel_cop × exp(cuantil) | `b32dd122b7f47c91e9c5956afd2bd14d3a2f1d75b55927849904a849f78699b2` |
| `#f9b6ff94c5` | calculo | nivel_cop × exp(cuantil) | `f9b6ff94c556b164efef4f6a38b6c954c5f49417bbd638ecb91de5e78c040f2a` |
| `#bc09c173a9` | calculo | nivel_cop × exp(cuantil) | `bc09c173a9ccfaf1d2f5e72daa1cfbd382a80832854587ef41801d9f07d07c44` |
| `#d11db62680` | calculo | nivel_cop × exp(cuantil) | `d11db626803e4edf30170fd28cee7a584ae130d18533f8af2844c9fd76c630a0` |
| `#1de45079f5` | calculo | nivel_cop × exp(cuantil) | `1de45079f521fe75e6602e04f8806a7cfb92e1425dae887ea479cac10f9fc7ff` |
| `#3c65f91530` | calculo | nivel_cop × exp(cuantil) | `3c65f91530ff963aac6272f843fc9c8bd4b25b1020816c9c0e5b132f1d4ff832` |
| `#96e22fdd77` | calculo | nivel_cop × exp(cuantil) | `96e22fdd77ed87792733def39e9b1685c99776acdd356a65f66c96532c88b5c8` |
| `#4cd4f0bdd2` | calculo | nivel_cop × exp(cuantil) | `4cd4f0bdd23fffeefabf4c637902b8eda536a15f472080def734140e9abc2944` |
| `#789f956271` | calculo | nivel_cop × exp(cuantil) | `789f956271b59f02ab2a7b78d12f4686f944a55c1746ea6c9277823a96f4eeca` |
| `#abbd31a28d` | calculo | nivel_cop × exp(cuantil) | `abbd31a28dfae68101c459ac8f5fcaaf01845d1bb73c7957ad07b05850cf647f` |
| `#637c6b8a23` | calculo | nivel_cop × exp(cuantil) | `637c6b8a23ad0717c7be2d88e12145c250bab4efaf2fd644e5a58739d686ef03` |
| `#54d40cfd69` | calculo | nivel_cop × exp(cuantil) | `54d40cfd69e0df6ac7ab6fb0242442ab8debf3c513228a12c3673874d2b2a8f5` |
| `#09a22f0ca1` | calculo | nivel_cop × exp(cuantil) | `09a22f0ca1052edc5921011bb684e750b2bc2e5ec11c5a98b43612f5dd85bf21` |
| `#a0474df757` | calculo | nivel_cop × exp(cuantil) | `a0474df7573e5faf049ae88b72abbbc4b03e7d56ff58b571fd1a156a821893c8` |
| `#d4f603f6eb` | calculo | nivel_cop × exp(cuantil) | `d4f603f6eb7f85aa909ea96ecfbfd9632c9c681f27ab799316675960bcaa8551` |
| `#ddf638e7e4` | calculo | nivel_cop × exp(cuantil) | `ddf638e7e456ba24f6ab5549560838c0a254d422b5bb912a56ab775158b3dbe5` |
| `#0073d8808a` | calculo | nivel_cop × exp(cuantil) | `0073d8808ad01492a1dc3d64fa5f2b92e4b6121820215e7a9b2097df7d17bc77` |
| `#4c210cb2ac` | calculo | nivel_cop × exp(cuantil) | `4c210cb2ac21dfd471dea1e0f33c509cb0992fe74ce6f475be4269298bfa0f8a` |
| `#5872bb97b1` | calculo | nivel_cop × exp(cuantil) | `5872bb97b1907a3f50c1577c6722d128147a34c0280ee15d957074dc8f92b97f` |
| `#d60a430553` | calculo | nivel_cop × exp(cuantil) | `d60a4305532d3019561f49de003e846a36d9f16f613456aaf4ecab28279bb449` |
| `#4ad82c8ea7` | calculo | nivel_cop × exp(cuantil) | `4ad82c8ea7625a9df7a41085c9dc1d8a35906285db13b46aa882804228bda3a5` |
| `#890658d29c` | calculo | nivel_cop × exp(cuantil) | `890658d29ca6f05bab2fe03613a65141e7d7692af17bdd81cfb8652a003a9d28` |
| `#257006b166` | calculo | nivel_cop × exp(cuantil) | `257006b16622c108b6ad7c72c8550d978050c4c014cbbbb5b0ef1a8ee1e88cb5` |
| `#6567f5d49d` | calculo | nivel_cop × exp(cuantil) | `6567f5d49dbab473da2f17ea4dda139801d35d3bf7d4968c8dd1c250e9a7fc98` |
| `#8f403e9e6e` | calculo | nivel_cop × exp(cuantil) | `8f403e9e6e917e4198aa523a97fac683d7a9c92f87671d3a7336fc7328152d7f` |
| `#0cf3001b13` | calculo | nivel_cop × exp(cuantil) | `0cf3001b13dfd65a0f92b9c86f75288c806a98faf57e55d55cb45086f269b410` |
| `#30e682bf5d` | calculo | nivel_cop × exp(cuantil) | `30e682bf5d2c6044d4f179daab5cd87c745855c75cebc54da300a734bfad872a` |
| `#7eeb1e1efd` | calculo | nivel_cop × exp(cuantil) | `7eeb1e1efdfe8b406d381ef3eb3351fe6cbf60c61e1b5584c7bfb93b8422b9ba` |
| `#002cd342ce` | calculo | nivel_cop × exp(cuantil) | `002cd342ce2c1081236e14385e61f5fdcccd677cfd8f25f8cd0e4bb1dea92c8f` |
| `#1431ef5d1d` | calculo | nivel_cop × exp(cuantil) | `1431ef5d1db2c96d3db456329425f71f3a811ef356c61515d28723e9af029b7d` |
| `#6345eebd79` | calculo | nivel_cop × exp(cuantil) | `6345eebd7930bd1da51f3836d8aef9d77546d4c2aa17b60728e1c7b02898c7b8` |
| `#90c3c7b8af` | calculo | nivel_cop × exp(cuantil) | `90c3c7b8afdf4154afe1d3d2d4d024cc21d0b4ea6a36b40c84c3f5f32119aff2` |
| `#34a249a0e5` | calculo | nivel_cop × exp(cuantil) | `34a249a0e59bd77906de13150dfb3d6842c0b56dc8f67d02f1fe857b0b6aab27` |
| `#cdb55d0f40` | calculo | nivel_cop × exp(cuantil) | `cdb55d0f40f2911f7460323b2eadbe6dfde403a6567cbe64087d085d07d7b82f` |
| `#ea8c4b7821` | calculo | nivel_cop × exp(cuantil) | `ea8c4b7821a363214185fb54f1abb346c5aaa623cddffe3ba8ddf3ee9a6420b8` |
| `#e40df64001` | calculo | nivel_cop × exp(cuantil) | `e40df64001800a445e92ad95ee787450efe8a0f61c69df1de09129b9954ad1e2` |
| `#dffaf1412d` | calculo | nivel_cop × exp(cuantil) | `dffaf1412dba0d592a9ee1f2dd03160c88e20aa016dd638b6ce7c180459e55c1` |
| `#24cc431f69` | calculo | nivel_cop × exp(cuantil) | `24cc431f692c3b480c357de5d994acafed9567d9d3206601565b55190ad6e307` |
| `#93d8da4471` | calculo | nivel_cop × exp(cuantil) | `93d8da447136f5247e2afcea85d1868c1fb1e8ab0e6d51197a8592b0bfe3823b` |
| `#c7161c9506` | calculo | nivel_cop × exp(cuantil) | `c7161c9506493b583017d9d2488fb04c2ffa6d1b5a587177bff7e78cd5636464` |
| `#6c426767b7` | calculo | nivel_cop × exp(cuantil) | `6c426767b7a6c641f3dc3b61812e6cf04566f9e3f2ebaa68074882e33da6f979` |
| `#e3f174b9b1` | calculo | nivel_cop × exp(cuantil) | `e3f174b9b1bcbd282cfa8cadbc9dd0e1066c582642d21f9ca5d1ac87cf2f017a` |
| `#c864c5348b` | calculo | nivel_cop × exp(cuantil) | `c864c5348b42eab682f612496cc1f5ef0d168d04da4654b6d0649c4ff60ef9a9` |
| `#d02d1d8c2e` | calculo | nivel_cop × exp(cuantil) | `d02d1d8c2e7a8c4a38cf959f4b4a923342afdd2669273326af30657be13c5d0d` |
| `#8c43ed11b6` | calculo | nivel_cop × exp(cuantil) | `8c43ed11b6c6bf9faf920cd5b308495c8999b35e3c67def1a89c72053eb4a7de` |
| `#ddea367a10` | calculo | nivel_cop × exp(cuantil) | `ddea367a10d83e1c557dc8462e988832ad753641d13b0d582f33ae86329d3f14` |
| `#288a1a975d` | calculo | nivel_cop × exp(cuantil) | `288a1a975d6581431aa91289f6319842a43168bbc4c38499ba471fe33c762a10` |
| `#0b4c6d0777` | calculo | nivel_cop × exp(cuantil) | `0b4c6d077786f31f770c877068dd4a9f089f251154b7eb0cefdcdee9ff386404` |
| `#1f68b79fc5` | calculo | nivel_cop × exp(cuantil) | `1f68b79fc542691b314009bc78da6240790c976981e79644094682a22dc2d0ed` |
| `#06856abc49` | calculo | nivel_cop × exp(cuantil) | `06856abc49c44b2b92c6295ae8591178f7ac3ecd11cd7cb8e09d8576fc463563` |
| `#41a8f38d9f` | calculo | nivel_cop × exp(cuantil) | `41a8f38d9f2aecc8afa56d3f010fb6c5b01b8ce6e24aca8db5d997f80dee6e6e` |
| `#7795482df3` | calculo | nivel_cop × exp(cuantil) | `7795482df3b1bcc1d7cde2ad54b7f49062d29004b444bd6990bd211272702e16` |
| `#30b666cdea` | calculo | nivel_cop × exp(cuantil) | `30b666cdea9232d5479db9839872819f4b328cbe9693bf64df027ca2d5066e82` |
| `#799e1b7f5f` | calculo | nivel_cop × exp(cuantil) | `799e1b7f5f825452630a37272fb5083c12f9711e837625da4c98ddeec581aea6` |
| `#dcb1d8a2bd` | calculo | nivel_cop × exp(cuantil) | `dcb1d8a2bdb8ec1ed3e278f1fbe34b50709f430cc6566e03a585fd4b46d206b3` |
| `#b3029b3a72` | calculo | nivel_cop × exp(cuantil) | `b3029b3a72093238d347649a710b47ba8f0d2036346966404874c8cd23e80d45` |
| `#e201d28dfb` | calculo | nivel_cop × exp(cuantil) | `e201d28dfbcb5dfd48dd180905dd6231f41bdb6a0c8efcf2a22ecaa3ac1ca148` |
| `#0329647b90` | calculo | nivel_cop × exp(cuantil) | `0329647b90c9d69f84b5547ee33b776e8b1593e49536f0717ea0318eb5fa24fe` |
| `#306871683f` | calculo | nivel_cop × exp(cuantil) | `306871683f479c437f0d8806e6a7812d380e935910f1e8253354ee0361708221` |
| `#230b2b47a4` | calculo | nivel_cop × exp(cuantil) | `230b2b47a4d35834ce6c8177985367cdf5b4a9c293f9d36b9bbf6be3b56b2950` |
| `#e8809e3587` | calculo | nivel_cop × exp(cuantil) | `e8809e3587771f776802d56c6502e2ea7ee9d017437bdfc7a5ce197e3b82e3fb` |
| `#041ac553be` | calculo | nivel_cop × exp(cuantil) | `041ac553be3d5445878de22b8d0e9233191487f6af73c1a1ca33ffa095fface3` |
| `#aebbe0ad9c` | calculo | nivel_cop × exp(cuantil) | `aebbe0ad9cbdf02c510cc658903f38a1fc17a7d6b80d282616160977bd887997` |
| `#b6a02dcbff` | calculo | nivel_cop × exp(cuantil) | `b6a02dcbff12ea28a9f49b87bae20540eea6df3ac40e3ce4a643fa9d89ca2fe1` |
| `#61a0b706c5` | calculo | nivel_cop × exp(cuantil) | `61a0b706c5e98ab24f7672825d39e0fccec53468f60c55e0bd94437f58d299cd` |
| `#8e83c2892b` | calculo | nivel_cop × exp(cuantil) | `8e83c2892b634164bd2b4726e0a8da548dae35fce684dbd25863eca493e0ea4e` |
| `#bfd31d87b5` | calculo | nivel_cop × exp(cuantil) | `bfd31d87b56eafd80795aa118e50b88ca8dcacd88fdb75cc9bfe7012e7cd4a13` |
| `#ac1f96331f` | calculo | nivel_cop × exp(cuantil) | `ac1f96331f6ca53d706efda63d6619fbf39f031b912611d743b8eae65e8ead90` |
| `#793542dec0` | calculo | nivel_cop × exp(cuantil) | `793542dec06b70e3b92778fc5a259f244f7d11a88cfb910a801437b557d999ca` |
| `#2c70913362` | calculo | nivel_cop × exp(cuantil) | `2c7091336252a217906438244a80b1e0c882fb735c7c13c7e6106b4bcad3c512` |
| `#08ed1bc3d7` | calculo | nivel_cop × exp(cuantil) | `08ed1bc3d79f4dbc210a0db4505b6e45bc010a8e7b338aacb27def323e748962` |
| `#cdb96d09c9` | dato | pronosticos/2026-12-21.json#divisa=BRL;nivel_cop | `cdb96d09c9f85938470502eeb71414a6824b371a2d39c39adc5ec03e29761371` |
| `#50aae5bb97` | dato | pronosticos/2026-12-21.json#divisa=CHF;nivel_cop | `50aae5bb97eac1f062878a7aaed33ad2b7d9555df3d3a7ee91dc3e6f436449c9` |
| `#f7fabf29df` | dato | pronosticos/2026-12-21.json#divisa=CNY;nivel_cop | `f7fabf29df022392d5133bbfce9638cf6badcddb816fbe5c2e2009484de9e05b` |
| `#9e266c5caf` | dato | pronosticos/2026-12-21.json#divisa=EUR;nivel_cop | `9e266c5caffc0f2f508f33202e9b32f755821a60a096ca98d77928117f7d8e3b` |
| `#b3436e3369` | dato | pronosticos/2026-12-21.json#divisa=JPY;nivel_cop | `b3436e3369b25076d7ee93a114a8d60414b0d87d995a94f2cdf7e689245b9b99` |
| `#970bb78bb1` | dato | pronosticos/2026-12-21.json#divisa=MXN;nivel_cop | `970bb78bb18b40ac1064018e84aa12ba61bdfd0b2f22ca428931d17f89ac3d3b` |
| `#a4a26ae3d4` | dato | pronosticos/2026-12-21.json#divisa=USD;nivel_cop | `a4a26ae3d476800d3bd1baba21d495e8e2414d5fd5118be803e9b090db9bd872` |
| `#261271976a` | dato | respaldo/prueba_final.json#cobertura;motor=bootstrap_est_filtrado;h=126;campo=cobertura | `261271976a8a99e45c7d0686cea8b6d4b5307522d151a46f79cea4d49010faf1` |
| `#d056fc2c27` | dato | respaldo/prueba_final.json#cobertura;motor=bootstrap_est_filtrado;h=126;campo=ic_inf | `d056fc2c27b244ab4c84450efc9c732b13610b6c79cf4f7806df13ddad732ea2` |
| `#6885c4bc5a` | dato | respaldo/prueba_final.json#cobertura;motor=bootstrap_est_filtrado;h=126;campo=ic_sup | `6885c4bc5ad480eab26db6f034cfdd7b5f0f73d4a026e4c81bbcb77ae699f815` |
| `#0954cae6d6` | dato | respaldo/prueba_final.json#cobertura;motor=bootstrap_est_filtrado;h=126;campo=n_efectivo | `0954cae6d606014bce7d223cd97dfc7002f713ed074d1ea9f0fb747dbccb7931` |
| `#596a548a9f` | dato | respaldo/prueba_final.json#cobertura;motor=bootstrap_est_filtrado;h=1;campo=cobertura | `596a548a9fcc3314d4b01ae3f29afd5716bdf46219abe2106c4b8943c882ed3a` |
| `#198851817d` | dato | respaldo/prueba_final.json#cobertura;motor=bootstrap_est_filtrado;h=1;campo=ic_inf | `198851817db9cf3ba5e6542abad2ec1b60ef3c2a25c46a0b79fe3ef52341d320` |
| `#3e92478beb` | dato | respaldo/prueba_final.json#cobertura;motor=bootstrap_est_filtrado;h=1;campo=ic_sup | `3e92478beb2f6595f86a44c4fce3a82d7678417bd9320d56193dbaf5fd9e035a` |
| `#8ed4be09f0` | dato | respaldo/prueba_final.json#cobertura;motor=bootstrap_est_filtrado;h=1;campo=n_efectivo | `8ed4be09f0321f815a4051a47f43df5e40fafba7f640b1899d3a8d965e6abac8` |
| `#451f44766a` | dato | respaldo/prueba_final.json#cobertura;motor=bootstrap_est_filtrado;h=21;campo=cobertura | `451f44766a6db33dec54566bc609aad7d40a6730cefb9c73a9a3bb0078f9f121` |
| `#0ba52be6fb` | dato | respaldo/prueba_final.json#cobertura;motor=bootstrap_est_filtrado;h=21;campo=ic_inf | `0ba52be6fb652bb67b4e58a55bed029a92a55bc52589d14b9c1f121ee89925d5` |
| `#1937c307f3` | dato | respaldo/prueba_final.json#cobertura;motor=bootstrap_est_filtrado;h=21;campo=ic_sup | `1937c307f3931424bba9090df250bfa8cfedade70feef388a5bcdf213ee0c744` |
| `#95595e43a8` | dato | respaldo/prueba_final.json#cobertura;motor=bootstrap_est_filtrado;h=21;campo=n_efectivo | `95595e43a85012a893d306216416a7d6cf4fb0d26a80e419c264fec52e64c80f` |
| `#e21c878bd1` | dato | respaldo/prueba_final.json#cobertura;motor=bootstrap_est_filtrado;h=252;campo=cobertura | `e21c878bd175ccfb6a35c30ac56b7a7895b565ee477ac60af3456e72fe7fb6f8` |
| `#a77aa68fca` | dato | respaldo/prueba_final.json#cobertura;motor=bootstrap_est_filtrado;h=252;campo=ic_inf | `a77aa68fca27b5f2aa279ca5d76e1c74b4687e4459c2e4a1464021ac5cd03dea` |
| `#e03cb1472f` | dato | respaldo/prueba_final.json#cobertura;motor=bootstrap_est_filtrado;h=252;campo=ic_sup | `e03cb1472f9b4da5d94003b0c44dd355343f8b374e2e436bf2ef9d64cfc27cd3` |
| `#f549e20b8c` | dato | respaldo/prueba_final.json#cobertura;motor=bootstrap_est_filtrado;h=252;campo=n_efectivo | `f549e20b8cd14b459ed8cced0a973dd11f896399083087626dfaa9f349c264df` |
| `#c0b3c4334d` | dato | respaldo/prueba_final.json#cobertura;motor=bootstrap_est_filtrado;h=5;campo=cobertura | `c0b3c4334d09664ec7d5df87fdb00cb70d1bae271ca947fea0fe50c4ea8593c9` |
| `#30d92cf8a8` | dato | respaldo/prueba_final.json#cobertura;motor=bootstrap_est_filtrado;h=5;campo=ic_inf | `30d92cf8a8632cd30e16ff0a91b4644b5c1784de7fb030029a5f1ec0d27ce1a7` |
| `#c45bb97908` | dato | respaldo/prueba_final.json#cobertura;motor=bootstrap_est_filtrado;h=5;campo=ic_sup | `c45bb9790864011a48101021de9ec690a5dbd6e26f50d542b9a6f787175ccb12` |
| `#b8217f3347` | dato | respaldo/prueba_final.json#cobertura;motor=bootstrap_est_filtrado;h=5;campo=n_efectivo | `b8217f3347ffc09e696971b6dfa114f2a81afb7110a0262a86582861abb1446c` |
| `#b470e9eb43` | dato | respaldo/prueba_final.json#cobertura;motor=bootstrap_est_filtrado;h=63;campo=cobertura | `b470e9eb43d7d529db40fe1b39697a315f0ee308eb46e687847be7ff57c3a4aa` |
| `#74e483b946` | dato | respaldo/prueba_final.json#cobertura;motor=bootstrap_est_filtrado;h=63;campo=ic_inf | `74e483b9466cb7094b398b310e918c36688b14140c5a355890ca13e5b6f0dfb0` |
| `#3a25050041` | dato | respaldo/prueba_final.json#cobertura;motor=bootstrap_est_filtrado;h=63;campo=ic_sup | `3a2505004110fef73c61cd5130f89f3c4f1b35b39fe2818f5e7bd7aed0f62a45` |
| `#333f1fc8fe` | dato | respaldo/prueba_final.json#cobertura;motor=bootstrap_est_filtrado;h=63;campo=n_efectivo | `333f1fc8fe748c26dfcb380b21bd5d6b7802eb8801652888f350f66c37ba9f82` |
| `#52d718f3fa` | dato | respaldo/prueba_final.json#confirmatorias;motor=bootstrap_est_filtrado;h=1;campo=p_holm | `52d718f3fa253bedca6a9ba9673368e76ad73f822e5d8c20dc7e770c78a06f4b` |
| `#bb93554f65` | dato | respaldo/prueba_final.json#confirmatorias;motor=bootstrap_est_filtrado;h=1;campo=relativo | `bb93554f659371d6e9d847791ab0b923f53b1a71a78c6c2d3a73291fb95a1a16` |
| `#445fc2e928` | dato | respaldo/prueba_final.json#confirmatorias;motor=bootstrap_est_filtrado;h=21;campo=p_holm | `445fc2e9282d12a10f53165cd0d03cc5f73aa83bc239fc9ab53241c84908a5ba` |
| `#9f9605e11f` | dato | respaldo/prueba_final.json#confirmatorias;motor=bootstrap_est_filtrado;h=21;campo=relativo | `9f9605e11fe788dcda9a189e94292da83f900dcb80b6b029083d627495c1125d` |
| `#73f6e8687a` | dato | respaldo/prueba_final.json#confirmatorias;motor=bootstrap_est_filtrado;h=5;campo=p_holm | `73f6e8687aab30b397bfe2c6f9450f61c40718ed704c17d3a028450427f5ebfb` |
| `#c55eb4b3d8` | dato | respaldo/prueba_final.json#confirmatorias;motor=bootstrap_est_filtrado;h=5;campo=relativo | `c55eb4b3d8716ddfde686443eda418a9588a6b550125a18492427610067e48c2` |
| `#ab4f595e91` | dato | respaldo/prueba_final.json#confirmatorias;motor=bootstrap_est_filtrado;h=63;campo=p_holm | `ab4f595e9154c9183fbdd51604d55e5df24af9aa828b4b8665baa02d6e4c34cf` |
| `#1387bf3af9` | dato | respaldo/prueba_final.json#confirmatorias;motor=bootstrap_est_filtrado;h=63;campo=relativo | `1387bf3af9f5fd8649a8c6f3f45e0c1e1347700d9eb4683c8e6cc3d5f3d4f87a` |
| `#3ac77ade3e` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=126;campo=cobertura | `3ac77ade3e53f59d912dc564ac0e0b402ddad22a3720a3b47aef01932bbd35e6` |
| `#30ff8495ea` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=126;campo=ic_inf | `30ff8495ea2455eb11ec16759aa4515a7bcd6a0c5948d081cdf56aa895066cbe` |
| `#e0e1a35829` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=126;campo=ic_sup | `e0e1a35829560ffb9ef313abc3e23b56c6d5e4b39cb2502005134cafe72d5e6c` |
| `#6efb9af355` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=126;campo=n_efectivo | `6efb9af3551eab6622f2fc5d044494ecb1c1a416bbf84c479ea2fff8aa9388b8` |
| `#f7853b2053` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=1;campo=cobertura | `f7853b205302d4060034793a555c45f83eed836ad94be75b1819c481e83aea33` |
| `#15e910c6ab` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=1;campo=ic_inf | `15e910c6abb8ce3ec57467b28d780000786bd0d5cfa112e681b6fd33453ee929` |
| `#c04f7b10f4` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=1;campo=ic_sup | `c04f7b10f479726760c28bffcca0ec8d8cbc3d1be2505fb3547bee3a93a5eb8b` |
| `#8a660925fe` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=1;campo=n_efectivo | `8a660925fed8aedc7afcfea153c0f9cc557ab026026c400a77d6892f72ecb5ac` |
| `#8dae8442c6` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=21;campo=cobertura | `8dae8442c6610474dda3b12e49eeea32d3b2e3f5e5333039831431ed1b9fb5bd` |
| `#01bb3e913b` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=21;campo=ic_inf | `01bb3e913b662581c12076b071901f7a3a6f55e2a2f10d3e8c84c931ce459da4` |
| `#cca60bab1c` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=21;campo=ic_sup | `cca60bab1c07375ab40ed64326ddb83686e39c7835215dd3d6518bf500576a5c` |
| `#e3d34351b2` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=21;campo=n_efectivo | `e3d34351b2b90441618c634779257b7b5db55426e83c5fa03e3cf95bc6ed10ff` |
| `#f5de36c4f5` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=252;campo=cobertura | `f5de36c4f5eb1108f170cd4512d2e1321f49010cc2eac3fda09c4d52b935857e` |
| `#c31687379a` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=252;campo=ic_inf | `c31687379a3102bdea266d001f870554e77881515e625985718f7c42cd053998` |
| `#b308b418b5` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=252;campo=ic_sup | `b308b418b53645487ca6756d321087a0ec9c96619233908eff3ef3f03e083a22` |
| `#b65b4e8bca` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=252;campo=n_efectivo | `b65b4e8bca6cec215e99662ece70e75854ebf606fb201423d5d787b14d7c6634` |
| `#4d63ae44bc` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=5;campo=cobertura | `4d63ae44bcd8da51e0e49e3cca94bc81298493b4733824f5f0242c62828ec390` |
| `#b46e5d9f93` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=5;campo=ic_inf | `b46e5d9f93c0b77a295c34c52de00e52a5268a0e0aefe73568db44866694e644` |
| `#577010a97a` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=5;campo=ic_sup | `577010a97a6564882685e4d72090c55eeb522bed569ed738b933700acf76d20c` |
| `#5b1027aee4` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=5;campo=n_efectivo | `5b1027aee4b23d3d7911fb6cb74f462158afa437686e86db0a5d0831a16cd7f9` |
| `#4c9c520f92` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=63;campo=cobertura | `4c9c520f92902e7f6ab40b13e60b65fd6bbe269467664d051a20ff0c47829c45` |
| `#743089cf51` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=63;campo=ic_inf | `743089cf51dfcc06bebbc92504d36d821a5cae58eacfbe9a8c3125356c676c5a` |
| `#80e91fa5f8` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=63;campo=ic_sup | `80e91fa5f8cd0c27bc83c18aeec4bcff5f41afed3c84c4ad08557dc550178fd2` |
| `#d57dd88fad` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=63;campo=n_efectivo | `d57dd88fad4b6aaca1a91b9c5dea13c4c3d83e94adc9e834d4599a876f0b1165` |
| `#70ac0926a7` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=126;campo=cobertura | `70ac0926a7a72cba74bd46dcd631338aa77899b99f896961f98e9ef4865c32db` |
| `#4a85f320a2` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=126;campo=ic_inf | `4a85f320a28d52b2787c33dbf0493d89dc1d5610852e7df69e2f0d870a056f48` |
| `#ebfe41200d` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=126;campo=ic_sup | `ebfe41200dcf34ea0b3ad00fa5ab9a226f740df5fa5b7066e41975e31ea0d5a2` |
| `#d968c86a80` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=126;campo=n_efectivo | `d968c86a806d30a23c4d8758a5bc43e229b538bb117025257ada3a4d2933f38e` |
| `#9c761301e2` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=1;campo=cobertura | `9c761301e2d108aa72d90191b92acec13d6b88fdb7ebfba75654d11b992084ee` |
| `#8a86235d27` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=1;campo=ic_inf | `8a86235d27383fce805ba410985fff5058fc512153aece8f98ddd12e3941bcb0` |
| `#b3a5787da5` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=1;campo=ic_sup | `b3a5787da5ef0b3a381a86ca780462dee0f3ac3ac5844ec1ab2882f1a7b678c5` |
| `#7da8e38ea3` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=1;campo=n_efectivo | `7da8e38ea39cbfe8071338fa55473a163d5773eb64511380bd59fc3c152c6310` |
| `#b75edb28bc` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=21;campo=cobertura | `b75edb28bc3f196b6d35f5359d9a73c731629a086f940947f0fed42c627fb8bd` |
| `#e65df2c723` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=21;campo=ic_inf | `e65df2c723e510ddb193a180a341af05dc61a6a955ac82f7053b7355d554ecde` |
| `#2195d2ed5e` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=21;campo=ic_sup | `2195d2ed5e1cd76a3b1a96aa6a1b0caf139a050f4d9993da3f7843eecfd8dc74` |
| `#c0a1099c1e` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=21;campo=n_efectivo | `c0a1099c1e53f5bcb44036223d2858893be99963fecf95d5866e41e57bf3c561` |
| `#6d46af4858` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=252;campo=cobertura | `6d46af4858b6ec36f450d009776fbdb1f4e5acda3ddda00dbd90f29c9e7bf3e7` |
| `#4a9d89f991` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=252;campo=ic_inf | `4a9d89f9916733cbdf6d8c7a3044c4aa0e23ca022d25335704c9cc344d2b2030` |
| `#5868e5fdfc` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=252;campo=ic_sup | `5868e5fdfcda275764ace33b5fac49bc8c76ac3cef90dbaab51b873d258074c4` |
| `#e8f8e9f2a7` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=252;campo=n_efectivo | `e8f8e9f2a77ad29b2551ec35425c87f72869fd590e6d75a14fc4f9d3cf53a487` |
| `#58c57ebc59` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=5;campo=cobertura | `58c57ebc5934e2127e28f7a6b0f37895f40a1b7cc8f5ad3371573d7ec47d6857` |
| `#5663a33c91` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=5;campo=ic_inf | `5663a33c917953bbc75723c83ee21986333c9187139146d45172d884773628f6` |
| `#16d8b44846` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=5;campo=ic_sup | `16d8b4484698f08bef5a2a80e68601a41b333f3da085c27a56f3e1ae34986d90` |
| `#877807b63f` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=5;campo=n_efectivo | `877807b63f5a49e4fddba72292874ef8e7723daa7fbe1be438d90cd620d56329` |
| `#09b870abfa` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=63;campo=cobertura | `09b870abfa754989348fb8272cede43a2717a2feb69046857808d68cd498b286` |
| `#1b522c1843` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=63;campo=ic_inf | `1b522c1843d55e0af4321017bb27b21faf5e7f6ec67a93e396dfd5e5620c40eb` |
| `#86c0b46a3d` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=63;campo=ic_sup | `86c0b46a3dca977896d0e1b409422ec4059bea1d65580e233d15746924083c8f` |
| `#1157fdd6f2` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=63;campo=n_efectivo | `1157fdd6f2c90d8687ba489d424d1dc220cfbe52c3543c808881c69a34c84f4b` |
| `#99ad24cd0a` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=126;campo=cobertura | `99ad24cd0a398386a0086a555b6f38eaed99794f1cfc3072e983cfa3e4039cec` |
| `#045336496d` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=126;campo=ic_inf | `045336496d8a1b04ccd1fa5590e749e5a6cd4c45c87512693791ef3b6473eee0` |
| `#369bf27a28` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=126;campo=ic_sup | `369bf27a28d80d9bd1f14f95e2eccc7bb8faf0aa52d192602bd50c80756a0a20` |
| `#957272a58f` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=126;campo=n_efectivo | `957272a58f11d5ef4247622102d948908ea958b797dda0c1e648fbd9c8f95d14` |
| `#b58cebe162` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=1;campo=cobertura | `b58cebe16293ac25b641d9fc73e0abf8b48583346e4fc12e0cd1450a7eb8ffe8` |
| `#6796aeb69a` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=1;campo=ic_inf | `6796aeb69aee3420ee4139c0e18ec6f4c22b00cda5d57c55c757ba5e3ace120e` |
| `#0e3e79cbd4` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=1;campo=ic_sup | `0e3e79cbd4348881c6507806d4cfb3a510d09cf602209473a00daf39133c72df` |
| `#68c08cde8c` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=1;campo=n_efectivo | `68c08cde8cfe1e989369fe3a5340239d563263f7253c402428c206ea9b9ab4ec` |
| `#a9931f8687` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=21;campo=cobertura | `a9931f8687b3ff65652455f1c4178ee35be727e7de622ed4b2a2ad7a545f4ee1` |
| `#e806073681` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=21;campo=ic_inf | `e806073681b05cd90467975b066808b2060a5065b4c052dbfcb88aed40a4f037` |
| `#87f8aa8ce2` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=21;campo=ic_sup | `87f8aa8ce246b955d083c208fe80ec0e98014391161165596aa2b55c84973c80` |
| `#ee268d4da1` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=21;campo=n_efectivo | `ee268d4da1a093daeec57736ebfb364039fb91039ac434d425695f3452bf4c5e` |
| `#03501a9a41` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=252;campo=cobertura | `03501a9a4148024791d6bab6c0eed3fe2097cbbd69bd8e0276466ad975b4e978` |
| `#1ab0ac7ac5` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=252;campo=ic_inf | `1ab0ac7ac59a05c1f31c26d742620e1743f1980ccfb7eacfeee567b79df6328e` |
| `#13ed089498` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=252;campo=ic_sup | `13ed08949805b0aecf3beee0d7aff2ccb11c9fca95bae981439dd009b0726266` |
| `#68e3fe19d9` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=252;campo=n_efectivo | `68e3fe19d96ce47330d4bd1d86878cf21b98146a16f834dc737b897311df5412` |
| `#acda036e16` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=5;campo=cobertura | `acda036e16183b8d7a398ba37172c3ffb1fcbf0433500d6e8f9b77b36afb3095` |
| `#bb980b7ee9` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=5;campo=ic_inf | `bb980b7ee9e356a0c5c429931d2727652de920c67cba9485134fe4fb76ee3b39` |
| `#d29ea69aa0` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=5;campo=ic_sup | `d29ea69aa037a446ff1f974add9d8ec34a7f891a31221806f5ac64aaee1412b5` |
| `#6d3628e410` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=5;campo=n_efectivo | `6d3628e410ca06d8e8870b080f0159cbcdcede56c28257757b211baee8a3f6b0` |
| `#a2aa276c76` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=63;campo=cobertura | `a2aa276c76e594ece85f5ff1a88525f533b31fd012988980f2be0647e75d42d2` |
| `#0beb37fb1a` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=63;campo=ic_inf | `0beb37fb1a368622856d7175ba2c3a410e4d4aa1cf7c21bcbb67359c14e81a18` |
| `#0d02b48f8d` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=63;campo=ic_sup | `0d02b48f8db3e44ffa431bc5cb55e98b18c14520b70cc1542fc02b65e85c1e7e` |
| `#2982e501b7` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=63;campo=n_efectivo | `2982e501b7606891b8291c3216ae024b7240cbeffe7f3bc59ddbed317bc8b842` |
| `#09ca3ed581` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=126;campo=cobertura | `09ca3ed58169d88ddae606df0ec4445c641b89fb30c6fa3785fbbe1910b3e135` |
| `#5c063a7917` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=126;campo=ic_inf | `5c063a7917c6f015a06d85fa9860d67c5a0e7be123a609e9876aa892d1f323e5` |
| `#d6d5c29c7f` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=126;campo=ic_sup | `d6d5c29c7f73e64c8842bb61c97a42cac2708fe13bf3810a423fe9b5f4280222` |
| `#d57e39d84f` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=126;campo=n_efectivo | `d57e39d84fc7794f43d3a6aa1ea8b968a7b148260ba5e6a940189c15caaff479` |
| `#a9a4a4becb` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=1;campo=cobertura | `a9a4a4becbdf5821a8bd0dd056510cf1872b8f2481753e801a5e00f5cc7a269b` |
| `#0cfce990a4` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=1;campo=ic_inf | `0cfce990a447728c4f6b1c66654b9e298670bea8f56ec14fc78b469059e1c3c2` |
| `#d646e94b38` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=1;campo=ic_sup | `d646e94b389f970298fb4daa921f778651ef9a4d7401023550182d2b52e1af62` |
| `#b2b6d9503d` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=1;campo=n_efectivo | `b2b6d9503d193622652948d047314d4fc439e4b5981655507564cccc1ebde637` |
| `#e7eaa6a1f4` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=21;campo=cobertura | `e7eaa6a1f41ea64eeb6b3e8a109000ad75216a0499bf9ca7097c7c00a495550e` |
| `#f245bc4015` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=21;campo=ic_inf | `f245bc4015314d1637568ab92ba6e1e1e8c9749e906e20b0a246426778e47633` |
| `#27f39b90f0` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=21;campo=ic_sup | `27f39b90f073455127c3385057ccc7c3a42f68b6f9063a0df407e7c848e56d19` |
| `#979084ceee` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=21;campo=n_efectivo | `979084ceee064b1f30f7661c5831fbec418b3bd40a1680a85d6bd3c022e9e939` |
| `#34c06f4146` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=252;campo=cobertura | `34c06f4146fa0a45743501b7bf5c189ef821321b01fdaaf8dc0ec3aa7de6c24a` |
| `#88b86cc8ea` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=252;campo=ic_inf | `88b86cc8ea35ffc272f5bfaabe165f849747bd2057628d524c9d3e5480e7b9ac` |
| `#8717aa5859` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=252;campo=ic_sup | `8717aa585958bbd104ecd5f863dcc6139ef4ea167b5075ea9d0680eba21d3481` |
| `#aee0f089e4` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=252;campo=n_efectivo | `aee0f089e4fb64718b727c378f5974cce49877413fcafc399469c085e888a80d` |
| `#6499316f11` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=5;campo=cobertura | `6499316f11231dbeb25ee9514a651653ffef374698be8f05a6e162f5b2671c8f` |
| `#2e4f8ca540` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=5;campo=ic_inf | `2e4f8ca54026d5fb7c47ec56f31bd49efaf2244d7a8d7bf46f59e89123cceeed` |
| `#0eb3548335` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=5;campo=ic_sup | `0eb354833580582fc20235b6b85ddb14b8318e4380a83557ddd6ca861de7dc6b` |
| `#ca8590e694` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=5;campo=n_efectivo | `ca8590e694557be122d69b0751fc5fe53dc9c440f3713b814438a630c3658fe7` |
| `#34a1bed5eb` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=63;campo=cobertura | `34a1bed5ebe50b5f61d50f3cd98e193f2efc8f0ada4a8c1f8d6307fb632c2022` |
| `#d6cd63eda9` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=63;campo=ic_inf | `d6cd63eda95ca9f9fce875bc82a9236c4db8b9d97f2ff829692e7fea96897fba` |
| `#d92544d94c` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=63;campo=ic_sup | `d92544d94cd4ab4ce7ec7f60848c8bd633e0af7ebe8949495cb3bba71873eaab` |
| `#2c026709d9` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=63;campo=n_efectivo | `2c026709d9a356764246af9eda0b5832e587a5e91a256ce877f1f50b34be9c33` |
| `#14e2d6fb29` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=126;campo=cobertura | `14e2d6fb2986a8806684fe8bc646b089e2a9382cf1d0b59606779b238d71989b` |
| `#f8d92a2abb` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=126;campo=ic_inf | `f8d92a2abbf75f9b2a9d40d5006f8f340e90a4ec2e91a37dabc889b19004e22e` |
| `#a933cd677f` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=126;campo=ic_sup | `a933cd677f2ab5d4bdf930504eb0b3e4fd285bd115e2b55515f97c4d792296a1` |
| `#4aab3b5d54` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=126;campo=n_efectivo | `4aab3b5d54f94c64873a94778f7e98074bb3814194f913b112f148d2a6fa6c2e` |
| `#16072f48ca` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=1;campo=cobertura | `16072f48ca009b5fdd6ca4a5c050b4565f4a713ed0c20faf8f21551ce334ab6e` |
| `#782bbc0688` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=1;campo=ic_inf | `782bbc06886d6825010dc8dae45bc6dbaf327a095d8c4b683bc2975727f8c2e8` |
| `#09ab4544c5` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=1;campo=ic_sup | `09ab4544c5d3b8e1a03e218d8f4d643c4e099aba6533412db6555684c14e32a7` |
| `#86680b749d` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=1;campo=n_efectivo | `86680b749d9f6ccd8d537c5ec6954d330d0b3388b20737531b2efc90885cc98f` |
| `#9d102e3fc2` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=21;campo=cobertura | `9d102e3fc2bbe04cba6af140f348e59250d5c1a10864ce972166d24208dfc431` |
| `#4d1d7e6c7e` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=21;campo=ic_inf | `4d1d7e6c7ed2e76edb854f3a6a436ee2fa2b4808d667582c3768370957e87511` |
| `#52a505f68a` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=21;campo=ic_sup | `52a505f68a257b907a59e2e7d10b8c2a021202f69e42e77d50fac76a4b78a79f` |
| `#3209822562` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=21;campo=n_efectivo | `320982256203cbfe56abaea56019e80d85d00f9623eb7bebded47705a68401e5` |
| `#09642c6680` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=252;campo=cobertura | `09642c66806b27338f58336836e61ac69c00969f1c067d728f5d36fb13a6ae38` |
| `#5bf939cbdd` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=252;campo=ic_inf | `5bf939cbdd4a5bb6c65c08042f11c8ad91ab54f0ccf8783f1576d759e03dd12c` |
| `#41bedd655a` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=252;campo=ic_sup | `41bedd655aedc13e5a8d9c8cef0dffdc3eabbaab354921a0ee6f59d3e86394cb` |
| `#b2170084cb` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=252;campo=n_efectivo | `b2170084cb392b6c0a496393884741b26fcfd7a944cdfcba46ad7c6c3c8005bd` |
| `#0b705d8340` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=5;campo=cobertura | `0b705d83408d23e72f26c16b080860619ad6706a0ff9c9603b20edeb59f06817` |
| `#3a74c459ea` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=5;campo=ic_inf | `3a74c459eab7bc3b9832d23e4515ae72b28abe2950b649d2106add7726284f5f` |
| `#49317211b9` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=5;campo=ic_sup | `49317211b94a0e56e01b82dd51f2bffe582692b0514ecaef7cbbd846ff44cd90` |
| `#e612cc5a19` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=5;campo=n_efectivo | `e612cc5a19183fe21264146d55c3a3f5db2d38e8c9428fc17089f8577f8edc61` |
| `#a67e73ab45` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=63;campo=cobertura | `a67e73ab45229f821054623d0c862390a77d3d78468cd2c078ff3d7bc8dce164` |
| `#d3f9c24521` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=63;campo=ic_inf | `d3f9c245214cdbe45b9d1052576496ae270d8fa6d65273e6afed26100339e74e` |
| `#cf915415b7` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=63;campo=ic_sup | `cf915415b709b0d897432eb4688cc9f841fee8039588822909c6bd97439c41c4` |
| `#5b36a64f37` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=63;campo=n_efectivo | `5b36a64f37055a9a0f21dfb3832ef7589ccd095bb0686b2f1eeae6ce928739b7` |
| `#4a48b34c70` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=126;campo=cobertura | `4a48b34c708e71e24436ea43ed8221e972c4105f1d4b5515404630565db32596` |
| `#d33ece045a` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=126;campo=ic_inf | `d33ece045add4df24fd9bc76a36af5d6d79c5e480bf2663d987b9df55e95b754` |
| `#f4cd594006` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=126;campo=ic_sup | `f4cd594006ce1393b2408dfaac0522303f0f655dafbab3df94ab59a5d8b781ca` |
| `#b9a87da9ac` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=126;campo=n_efectivo | `b9a87da9ac612f55dac8cce680ef546e9876af18ab802a1085d71d7525963228` |
| `#1f9b3d57b2` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=1;campo=cobertura | `1f9b3d57b227c040a1df72a31c953d2fc7709ba4aae1a75a2955f7cb22d13903` |
| `#dae562b815` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=1;campo=ic_inf | `dae562b81532f30102bf79fb6998da77af20ce43dcd87abf27fe3d0eff731b72` |
| `#be0d3949d8` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=1;campo=ic_sup | `be0d3949d8e6b76cba54aa2ee53c5a2b686487ca51f7e45d1b922422be12d8ad` |
| `#148c107a8e` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=1;campo=n_efectivo | `148c107a8e2c1837272521e58122d6a047f2b0fd10c5e125e784b8e8334a2cde` |
| `#289aec231d` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=21;campo=cobertura | `289aec231d370982f072c7f1e63849ed460a5ed2e8d16edfd03cec242ca25d33` |
| `#5f0c2494ed` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=21;campo=ic_inf | `5f0c2494ed1f8f7f06cbde330c38b4457d4f818fa5b8b09fa97fb732a1e821c4` |
| `#7ed2812600` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=21;campo=ic_sup | `7ed2812600983570e9279ae492cfb5b7d0c17c3a7b5f3e95c11f2f652a0d308a` |
| `#aab0401470` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=21;campo=n_efectivo | `aab04014704d446b8283f112ed054c65f37b7fdc2d5d7509ff4c64ccd621f10c` |
| `#14e1e16e95` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=252;campo=cobertura | `14e1e16e95e62b1c431735f3ce35fea725882eea9fc69c4c5d8714bb851cc5ae` |
| `#50f72eadef` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=252;campo=ic_inf | `50f72eadef9cc19b3e6d48c0e48959183cf5acb4c72ad26bf679a30b49cb14ee` |
| `#0b529c1705` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=252;campo=ic_sup | `0b529c17052e35b4d322b6c3e72b93b5e01882bf330af4dcc0fd3947b648712f` |
| `#265e9b0736` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=252;campo=n_efectivo | `265e9b073637dd8df68dff4cf90f12570e1326dc4db10aabd33f8d5881df92aa` |
| `#16a1c1dfb9` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=5;campo=cobertura | `16a1c1dfb9e2d4308f9320dc0e6e46e18aeb167aae627242293ed7c2453c7e02` |
| `#678111f4ab` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=5;campo=ic_inf | `678111f4abb4caf0a876c6ad15d03c6039ec0ab7f78fb65e6ba3ebdf36980db8` |
| `#450f0eb971` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=5;campo=ic_sup | `450f0eb971354602d3ff62bcfa8e0bea1fcc03f5b325e4571c7ed39d8b37033c` |
| `#9356ea7e7b` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=5;campo=n_efectivo | `9356ea7e7b15d8b53b7169838e56104cdd9dbba51e4bab6c152e6ef71c561f13` |
| `#946e54ef54` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=63;campo=cobertura | `946e54ef549c6e2b0000eee6b61277088a9289b999411a35f4eae7af147659d4` |
| `#3a74dbdfc6` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=63;campo=ic_inf | `3a74dbdfc64d087e2aad1891d460bb6425edea8e7610e3bc4a1b3754902682d8` |
| `#a558c878ea` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=63;campo=ic_sup | `a558c878ea1cdcc7f169d2a7f65946f1045a2716f5238397490ed112a0f28e83` |
| `#77d5b0fc3e` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=63;campo=n_efectivo | `77d5b0fc3ee0ce4466e257efffb5371489e91eb66f5c116c5bdb8c03a9b2138b` |
| `#521b030f9c` | dato | respaldo/prueba_multidivisa.json#confirmatorias;divisa=BRL;motor=bootstrap_est_filtrado;h=1;campo=p_holm | `521b030f9c33514e1439c60913921ba0bce825b4f44a9eb9ee7f8765c7574d03` |
| `#9e938cc294` | dato | respaldo/prueba_multidivisa.json#confirmatorias;divisa=BRL;motor=bootstrap_est_filtrado;h=1;campo=relativo | `9e938cc2942ddbe7e7aa515c847b18c3f369331cc1f5209c1b839c20df5622e3` |
| `#a5362d4604` | dato | respaldo/prueba_multidivisa.json#confirmatorias;divisa=CHF;motor=bootstrap_est_filtrado;h=1;campo=p_holm | `a5362d4604f81eae29f5b5a758ac6b436ce764bc71753eba68386e1505176594` |
| `#b70a8b7eea` | dato | respaldo/prueba_multidivisa.json#confirmatorias;divisa=CHF;motor=bootstrap_est_filtrado;h=1;campo=relativo | `b70a8b7eea96250a4b538cfc5539109df9e8e28280507219f04a75026675d54e` |
| `#ec48bac4e6` | dato | respaldo/prueba_multidivisa.json#confirmatorias;divisa=CNY;motor=bootstrap_est_filtrado;h=1;campo=p_holm | `ec48bac4e6a0a37f2fecff3d386b149370f4d8ce9145b1a19640a41baad0c9d6` |
| `#ebeeb84141` | dato | respaldo/prueba_multidivisa.json#confirmatorias;divisa=CNY;motor=bootstrap_est_filtrado;h=1;campo=relativo | `ebeeb84141ee5c46b532f2e77299eecd42d43ef16fbe6177e2e781cc768b294f` |
| `#73ef422895` | dato | respaldo/prueba_multidivisa.json#confirmatorias;divisa=EUR;motor=bootstrap_est_filtrado;h=1;campo=p_holm | `73ef4228952e0e69869dc4bab80ab9bd515160025936c613f13a3edea95c4ab8` |
| `#6ab07ee46f` | dato | respaldo/prueba_multidivisa.json#confirmatorias;divisa=EUR;motor=bootstrap_est_filtrado;h=1;campo=relativo | `6ab07ee46f57d7ff20c23097bbf5ea72d3fbfbb19a002e37d79a35c96f2a13a2` |
| `#8ef56ad9c9` | dato | respaldo/prueba_multidivisa.json#confirmatorias;divisa=JPY;motor=bootstrap_est_filtrado;h=1;campo=p_holm | `8ef56ad9c94a7f82567a0f1c1942f0b082015509e7bdb8bbaa513f77921429e7` |
| `#28cfa26af9` | dato | respaldo/prueba_multidivisa.json#confirmatorias;divisa=JPY;motor=bootstrap_est_filtrado;h=1;campo=relativo | `28cfa26af94ffed3d1bf9d6264d7a08dc649dba09fdbdc2cc119ffa2f73c574e` |
| `#7939df3238` | dato | respaldo/prueba_multidivisa.json#confirmatorias;divisa=MXN;motor=bootstrap_est_filtrado;h=1;campo=p_holm | `7939df323805d433b79aace7dd40470b0b8de37b842c3192e891728afeed6eea` |
| `#6171ee3dbd` | dato | respaldo/prueba_multidivisa.json#confirmatorias;divisa=MXN;motor=bootstrap_est_filtrado;h=1;campo=relativo | `6171ee3dbdd2998ab62361a8dfc9980c255cc931dadd2db5ee6a461d286338ee` |
