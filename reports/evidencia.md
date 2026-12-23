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
| BRL | 1 | ● Respaldado | hipótesis confirmatoria aprobada con Holm | 0,991 `#a7c113b92c` | 0,045 `#a3a9bd960a` | 0,949 `#04fd635c45` (0,94 `#c0e8a24c78` a 0,96 `#acdb10ec72`) | 1.557 `#31571a9475` |
| BRL | 5 | ◐ Descriptivo | sin prueba confirmatoria | — | — | 0,956 `#ae4a9ed3d1` (0,93 `#7055be3aab` a 0,98 `#affd1b3121`) | 311 `#29d1ca22cb` |
| BRL | 21 | ◐ Descriptivo | sin prueba confirmatoria | — | — | 0,981 `#55d791212a` (0,93 `#68f9634679` a 1,00 `#46da27aae5`) | 74 `#76e11faf9c` |
| BRL | 63 | ◐ Descriptivo | sin prueba confirmatoria; solo 25 ventanas independientes | — | — | 0,980 `#61256a272f` (0,86 `#55b90bb2e6` a 1,00 `#26d62f337d`) | 25 `#a90ae8daf3` |
| BRL | 126 | ◐ Descriptivo | sin prueba confirmatoria; solo 11 ventanas independientes | — | — | 1,000 `#67abb0e214` (0,72 `#3e1d1da25e` a 1,00 `#94e5025e74`) | 11 `#564a775313` |
| BRL | 252 | ◐ Descriptivo | sin prueba confirmatoria; solo 5 ventanas independientes | — | — | 0,996 `#03672854c3` (0,48 `#a31c762358` a 1,00 `#cb8316bf3d`) | 5 `#d7c33185c4` |
| CHF | 1 | ● Respaldado | hipótesis confirmatoria aprobada con Holm | 0,988 `#e14f242c7d` | 0,045 `#e7379b4171` | 0,950 `#4793b5fd21` (0,94 `#601c67aad7` a 0,96 `#e443f179f2`) | 1.557 `#488793ebd0` |
| CHF | 5 | ◐ Descriptivo | sin prueba confirmatoria | — | — | 0,949 `#98f617f61e` (0,92 `#cd61077435` a 0,97 `#987c2e8f62`) | 311 `#a23fbea9a8` |
| CHF | 21 | ◐ Descriptivo | sin prueba confirmatoria | — | — | 0,929 `#3f9da53318` (0,85 `#c78a92a16e` a 0,98 `#266e3a8d84`) | 74 `#74584403a9` |
| CHF | 63 | ◐ Descriptivo | sin prueba confirmatoria; solo 25 ventanas independientes | — | — | 0,954 `#b4e4f914e5` (0,80 `#b3e9ffa4be` a 1,00 `#bd22cd3b4a`) | 25 `#7e3a036ac2` |
| CHF | 126 | ◐ Descriptivo | sin prueba confirmatoria; solo 11 ventanas independientes | — | — | 1,000 `#9d38277f8d` (0,72 `#edd1b1e232` a 1,00 `#dc4054a707`) | 11 `#e9c509151a` |
| CHF | 252 | ◐ Descriptivo | sin prueba confirmatoria; solo 5 ventanas independientes | — | — | 0,942 `#f50ef44ac8` (0,48 `#5fa57c5fd5` a 1,00 `#3cc73b3836`) | 5 `#41cec40098` |
| CNY | 1 | ● Respaldado | hipótesis confirmatoria aprobada con Holm | 0,979 `#6d742321be` | 0,001 `#764f18f680` | 0,952 `#605a0b1ea8` (0,94 `#beca3fcbdc` a 0,96 `#b44b321a0d`) | 1.557 `#34d485d488` |
| CNY | 5 | ◐ Descriptivo | sin prueba confirmatoria | — | — | 0,958 `#846cd0b412` (0,93 `#bc0efec3ff` a 0,98 `#2b05baf48b`) | 311 `#98e3b63deb` |
| CNY | 21 | ◐ Descriptivo | sin prueba confirmatoria | — | — | 0,953 `#2c8d3718bb` (0,89 `#80a384fc79` a 0,99 `#94fc4777bc`) | 74 `#5864c13ae1` |
| CNY | 63 | ◐ Descriptivo | sin prueba confirmatoria; solo 25 ventanas independientes | — | — | 0,952 `#64cadd69a9` (0,80 `#82c287da4a` a 1,00 `#d013ee737c`) | 25 `#3f3b48e734` |
| CNY | 126 | ◐ Descriptivo | sin prueba confirmatoria; solo 11 ventanas independientes | — | — | 0,968 `#f030af4070` (0,72 `#c77857378a` a 1,00 `#a6b2d8e68e`) | 11 `#6b48832c6a` |
| CNY | 252 | ◐ Descriptivo | sin prueba confirmatoria; solo 5 ventanas independientes | — | — | 1,000 `#1187563dad` (0,48 `#19bdefc9c4` a 1,00 `#9319cb52ac`) | 5 `#76fc766c7b` |
| EUR | 1 | ● Respaldado | hipótesis confirmatoria aprobada con Holm | 0,987 `#6c1651ce1a` | 0,045 `#67bbe4a49f` | 0,949 `#cfb17b8cb7` (0,94 `#19cf2f8ea0` a 0,96 `#26c97083eb`) | 1.557 `#86443b8faf` |
| EUR | 5 | ◐ Descriptivo | sin prueba confirmatoria | — | — | 0,947 `#281a515c43` (0,91 `#7d44a58d6b` a 0,97 `#592050a44b`) | 311 `#a257022cd6` |
| EUR | 21 | ◐ Descriptivo | sin prueba confirmatoria | — | — | 0,945 `#afd7539a5c` (0,87 `#dc3f16d3a9` a 0,99 `#03b2ba9e1d`) | 74 `#60046e6f70` |
| EUR | 63 | ◐ Descriptivo | sin prueba confirmatoria; solo 25 ventanas independientes | — | — | 0,956 `#b530e4f2c7` (0,80 `#97dafa949d` a 1,00 `#078b1bbc70`) | 25 `#1816bfe89d` |
| EUR | 126 | ◐ Descriptivo | sin prueba confirmatoria; solo 11 ventanas independientes | — | — | 0,998 `#fc3502fd9d` (0,72 `#ee75eba108` a 1,00 `#bde8be7a3a`) | 11 `#8d024c17f9` |
| EUR | 252 | ◐ Descriptivo | sin prueba confirmatoria; solo 5 ventanas independientes | — | — | 0,954 `#9049fcce42` (0,48 `#9eb4df851b` a 1,00 `#0711482f84`) | 5 `#923aad2ae1` |
| JPY | 1 | ● Respaldado | hipótesis confirmatoria aprobada con Holm | 0,988 `#8218c89fb7` | 0,045 `#90f14b9508` | 0,952 `#d7afc1a215` (0,94 `#7c784002e9` a 0,96 `#0273dd5541`) | 1.557 `#1f82000e54` |
| JPY | 5 | ◐ Descriptivo | sin prueba confirmatoria | — | — | 0,944 `#894ec3fbff` (0,91 `#ba552394ab` a 0,97 `#3cc530bf0b`) | 311 `#e0601d07b4` |
| JPY | 21 | ◐ Descriptivo | sin prueba confirmatoria | — | — | 0,938 `#b9a017f8e6` (0,85 `#f061ad2adf` a 0,98 `#47727cc31e`) | 74 `#6d72c3e3c8` |
| JPY | 63 | ◐ Descriptivo | sin prueba confirmatoria; solo 25 ventanas independientes | — | — | 0,916 `#8fedd3bb9c` (0,74 `#f4f0b1e1f8` a 0,99 `#45592a0afb`) | 25 `#7fb6fe0f34` |
| JPY | 126 | ◐ Descriptivo | sin prueba confirmatoria; solo 11 ventanas independientes | — | — | 0,944 `#c5210f8ad6` (0,59 `#a38c3af9a1` a 1,00 `#4d1bf35625`) | 11 `#881e55e7b6` |
| JPY | 252 | ◐ Descriptivo | sin prueba confirmatoria; solo 5 ventanas independientes | — | — | 0,873 `#96d35bb6d3` (0,28 `#28c6a570b8` a 0,99 `#d637ecc8ed`) | 5 `#4db2a0eee7` |
| MXN | 1 | ◐ Descriptivo | confirmatoria no aprobada | 0,993 `#cd3cb48ca0` | 0,088 `#62e7d2d091` | 0,954 `#65c45d7fa5` (0,94 `#636c40e2af` a 0,96 `#81ade39f74`) | 1.557 `#80f93b7254` |
| MXN | 5 | ◐ Descriptivo | sin prueba confirmatoria | — | — | 0,960 `#044071fd00` (0,93 `#86872ba06d` a 0,98 `#d2a1c7bb76`) | 311 `#f8f7128535` |
| MXN | 21 | ◐ Descriptivo | sin prueba confirmatoria | — | — | 0,970 `#8f9af5effa` (0,91 `#fbb73072df` a 1,00 `#73a783e8a0`) | 74 `#c358e92fe9` |
| MXN | 63 | ◐ Descriptivo | sin prueba confirmatoria; solo 25 ventanas independientes | — | — | 0,992 `#f7629582a5` (0,86 `#81a5b8bd84` a 1,00 `#63ed09545c`) | 25 `#6f843378e6` |
| MXN | 126 | ◐ Descriptivo | sin prueba confirmatoria; solo 11 ventanas independientes | — | — | 0,990 `#1f7ac42264` (0,72 `#ae3a376f8c` a 1,00 `#f4480c7724`) | 11 `#b582c0bcf0` |
| MXN | 252 | ◐ Descriptivo | sin prueba confirmatoria; solo 5 ventanas independientes | — | — | 0,996 `#7c270af984` (0,48 `#319b6cf7ea` a 1,00 `#121cf02fd1`) | 5 `#f6463caabc` |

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
| `#67abb0e214` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=126;campo=cobertura | `67abb0e214b87f78983ce02e1e95964c5f4f3d871bf6282e9da6f791ae0aadd8` |
| `#3e1d1da25e` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=126;campo=ic_inf | `3e1d1da25e397f9fa86e26a95e74b9cc2f38394bb538dbcd14bf11caa821ae64` |
| `#94e5025e74` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=126;campo=ic_sup | `94e5025e74d14aa11b03f5a149838b531ac1259cae8fd326267bcee0486dd5a8` |
| `#564a775313` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=126;campo=n_efectivo | `564a775313309ca85f6d7f48aac21ccd811cf0557d761612287f5a11fa90bc7e` |
| `#04fd635c45` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=1;campo=cobertura | `04fd635c45671315435836927455d9d3af1d4410c5ded2bde11e02dac0fc0a3a` |
| `#c0e8a24c78` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=1;campo=ic_inf | `c0e8a24c78b9cc2b1658b8a1834f18348291983b0c327de3d8d0bb7b07d1e7cf` |
| `#acdb10ec72` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=1;campo=ic_sup | `acdb10ec72441b4a179d01e1d7ae0ad4e55e07645fdc76e11808d1ca54413cee` |
| `#31571a9475` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=1;campo=n_efectivo | `31571a9475841cf2537018490e7760038c083a319c921cd891ce0281020e1e1e` |
| `#55d791212a` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=21;campo=cobertura | `55d791212a28bb491aed267122df2dbcf5adfdf3fb0a59a2355d73698fc62011` |
| `#68f9634679` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=21;campo=ic_inf | `68f9634679c58b6ea76bab3cac54bf315ee7ab8675a6f37f1a644ba44333cc67` |
| `#46da27aae5` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=21;campo=ic_sup | `46da27aae514302d554cbc7d276350a3b92d809f8a3fbd06c25a1e99605b730d` |
| `#76e11faf9c` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=21;campo=n_efectivo | `76e11faf9ce117ca3c5970f72d4bde3682b55899df06d59e811d88538f49c825` |
| `#03672854c3` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=252;campo=cobertura | `03672854c3de01701753b3baea30db59f317c2a72ada09ec60ae9769b7dbda23` |
| `#a31c762358` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=252;campo=ic_inf | `a31c7623586e1e16844290e47a25c281b2950b75b27489ac1624fa6330ca5768` |
| `#cb8316bf3d` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=252;campo=ic_sup | `cb8316bf3de78f63e07180f8265970eea2e612aea744a55ad706d83f162ec56e` |
| `#d7c33185c4` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=252;campo=n_efectivo | `d7c33185c4437a0d2c6f0369493feb6e9e4494b93d0ca524cb9cfe910fe37052` |
| `#ae4a9ed3d1` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=5;campo=cobertura | `ae4a9ed3d1d9b30c5567c222c532a01694dfb35b6681b807a935e90e834991a0` |
| `#7055be3aab` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=5;campo=ic_inf | `7055be3aab8935bc0b3b4818d4e72920e57581adc9f26c94d4203859a5b58fe3` |
| `#affd1b3121` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=5;campo=ic_sup | `affd1b3121f7388061a3503d0c08d41cc927e3baf5603e3e65d5525999bfa217` |
| `#29d1ca22cb` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=5;campo=n_efectivo | `29d1ca22cbcbead0b960d119e10738a46cb901ce14b1c8e41b0f03a4f104f35a` |
| `#61256a272f` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=63;campo=cobertura | `61256a272f8f95a53ba73248b3e38618af47f59963610306b50fb9065307f8cf` |
| `#55b90bb2e6` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=63;campo=ic_inf | `55b90bb2e67dab5000c969b945167a9959948ef10fa9d1017c8265a36da9031d` |
| `#26d62f337d` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=63;campo=ic_sup | `26d62f337d0625f88afe415c997037e50b575664087fb7d77cfe999a58cc5744` |
| `#a90ae8daf3` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=BRL;motor=bootstrap_est_filtrado;h=63;campo=n_efectivo | `a90ae8daf3e163b467220424dfb6451460fa06d27b861b8bda2c5c7990813490` |
| `#9d38277f8d` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=126;campo=cobertura | `9d38277f8df87e56ba25fce77940fd5315cc362c4f8a2d76d36638d2228130db` |
| `#edd1b1e232` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=126;campo=ic_inf | `edd1b1e232f8962707e9dfa59acf18a07104d32a1beb27a9a95d924b0e5e8c2a` |
| `#dc4054a707` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=126;campo=ic_sup | `dc4054a707c206843813a7ddfad59c1c5d78c3c7d2e594e3e2b5a07c80695241` |
| `#e9c509151a` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=126;campo=n_efectivo | `e9c509151ad9864a1005354c288c82f2c3d402216b0f60349b673ff858d45da3` |
| `#4793b5fd21` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=1;campo=cobertura | `4793b5fd21ad358ac8435dd433874998b3b77351a7889c2c243e3b044e1df407` |
| `#601c67aad7` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=1;campo=ic_inf | `601c67aad760829d609a7be497adef0840c60b1c714dd3fcf11955833dcc4322` |
| `#e443f179f2` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=1;campo=ic_sup | `e443f179f28ef18bd266d20cc0fdec25eca53cc04dbab110c363633ba0c41664` |
| `#488793ebd0` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=1;campo=n_efectivo | `488793ebd08ce155168ecd29f64d7558220929e40b125edab5f23e6ba139ba83` |
| `#3f9da53318` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=21;campo=cobertura | `3f9da53318dad4809030ae24326e79501707384d10b671e1ba0d911ceaf57258` |
| `#c78a92a16e` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=21;campo=ic_inf | `c78a92a16e1ddc2243017f83a844dd49143ae1a83c3246de0e3f1b42bb001814` |
| `#266e3a8d84` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=21;campo=ic_sup | `266e3a8d848fc19a9a9cb9d6f0e4cfb52ff036e6a4f63163bf98f164212d6de2` |
| `#74584403a9` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=21;campo=n_efectivo | `74584403a972d90e306e5bf7325415994576a80e2006ae2b3832854449d7eeaa` |
| `#f50ef44ac8` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=252;campo=cobertura | `f50ef44ac8e6128cc09584a1a169a66a2dd40f4815cfbc88483719ce1078263c` |
| `#5fa57c5fd5` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=252;campo=ic_inf | `5fa57c5fd5a0d59021107d107b3be549a3f248ab918cdc8c599b3d59d780835a` |
| `#3cc73b3836` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=252;campo=ic_sup | `3cc73b383664814828e3c04c0494b4db982f3be869b70bb968b62b1042ecae47` |
| `#41cec40098` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=252;campo=n_efectivo | `41cec40098106590f5fe70c07c299e65023f109c852eed421abad45f7f10e84f` |
| `#98f617f61e` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=5;campo=cobertura | `98f617f61e5bf79d6a049e68a841fdcaff5e5522d68620a8a4d2c66fb0b37c7c` |
| `#cd61077435` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=5;campo=ic_inf | `cd610774356dfa0f1a778c00516e315fab0356ee2fdeb643b10c71f1e97e5b19` |
| `#987c2e8f62` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=5;campo=ic_sup | `987c2e8f629bd2a5d0433e6dba3aa8fd23735f340b7605e6dee6be7fb3912c33` |
| `#a23fbea9a8` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=5;campo=n_efectivo | `a23fbea9a8bd3ea4eda63c2d1c2bbf6e41da6c6376743c88a9b531302b8f0fcf` |
| `#b4e4f914e5` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=63;campo=cobertura | `b4e4f914e56e053252c1dbf86caf47372256bb03d92a64af6210326db5cdbadd` |
| `#b3e9ffa4be` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=63;campo=ic_inf | `b3e9ffa4be0dad104622f58c14456ecd7b94ad67e140c6dbfc91567996e1085c` |
| `#bd22cd3b4a` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=63;campo=ic_sup | `bd22cd3b4a5e519236fc34389eb00ef0145a10d3f4cf188a6de17e96683af559` |
| `#7e3a036ac2` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CHF;motor=bootstrap_est_filtrado;h=63;campo=n_efectivo | `7e3a036ac2d295f65e25d64cfd315c28209dcacb1de9fb615f79b4e10b0fccd3` |
| `#f030af4070` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=126;campo=cobertura | `f030af4070b753d964be9f889dedd889a7b27068e468c369d33e0ea88a03a082` |
| `#c77857378a` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=126;campo=ic_inf | `c77857378ad278fca72cc5c2c710a8f9efdc1c640151e538e34696480abc1d1b` |
| `#a6b2d8e68e` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=126;campo=ic_sup | `a6b2d8e68e98e726d128c2fc90657cce72973a5a48b84a6f6afa60d6300c06e7` |
| `#6b48832c6a` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=126;campo=n_efectivo | `6b48832c6a40310c228f786780821b7a5cd8a85b6d85692b7af72c70fe694bba` |
| `#605a0b1ea8` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=1;campo=cobertura | `605a0b1ea8fda9513d33c6c2c6412e83137282878f6409de3f588d866fd09db2` |
| `#beca3fcbdc` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=1;campo=ic_inf | `beca3fcbdc40bb3103b7ff1fede097361f1e28f04c6e6f0bbcaeb1535112b137` |
| `#b44b321a0d` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=1;campo=ic_sup | `b44b321a0db1c42e72c0443309e2b4601075edf8501919eaff0a672813ffaa6e` |
| `#34d485d488` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=1;campo=n_efectivo | `34d485d488ea4c7eb2179dfb8b03b42bf262910592540e263ff95aa4b1ab2184` |
| `#2c8d3718bb` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=21;campo=cobertura | `2c8d3718bb01ac5b9f71ee3f846441cef5b2c59304f5e676de2d0c9e65742cfe` |
| `#80a384fc79` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=21;campo=ic_inf | `80a384fc797b3680edd4297639a0feed51150976323748d79f423b7df5d819ae` |
| `#94fc4777bc` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=21;campo=ic_sup | `94fc4777bc7be00339b09b4745bb6684cbb7388ae522889f966a0dc8e2998bf9` |
| `#5864c13ae1` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=21;campo=n_efectivo | `5864c13ae1ea35c9c44d83a0f31f2af85b6c39ca83ac550ba4ca0811e9152121` |
| `#1187563dad` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=252;campo=cobertura | `1187563dad8e193ef4fed320d7b95ad0b970810decff59dd1023cf74666994f8` |
| `#19bdefc9c4` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=252;campo=ic_inf | `19bdefc9c4e29f44fc730507c6d4bdb9c98590517ede940b82a1c48e264a8277` |
| `#9319cb52ac` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=252;campo=ic_sup | `9319cb52ac069263e2cb1b89111845bf3dcc26865cd2f2bc8168b14156c53c44` |
| `#76fc766c7b` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=252;campo=n_efectivo | `76fc766c7ba469bf7ef962989e57d8e5edfe145f38e4834d536f5daad89a1848` |
| `#846cd0b412` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=5;campo=cobertura | `846cd0b4126cdff7b4bdf319403700c409472eaeed7585552c624ec613b1b119` |
| `#bc0efec3ff` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=5;campo=ic_inf | `bc0efec3ff8bbeafc0d6e759e88af50ce20d0d84fbc621e3b25c082b695d998b` |
| `#2b05baf48b` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=5;campo=ic_sup | `2b05baf48b7bf4b79d267d49ccdd100f2955f33a7efa4fdb55f551f71d63abc7` |
| `#98e3b63deb` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=5;campo=n_efectivo | `98e3b63deb9122e7f7b5b27b1db326220c67dfb1b3e6831b5a8500fb58d43f1c` |
| `#64cadd69a9` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=63;campo=cobertura | `64cadd69a9d998bc00b2d51961a626e1dcf5dc461ab139aa450400036432bc68` |
| `#82c287da4a` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=63;campo=ic_inf | `82c287da4a71422bcd8673e9be088222c84381c5ce4a3163db6abc4a185c6c27` |
| `#d013ee737c` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=63;campo=ic_sup | `d013ee737c36f837a763c4062d0a410c0cdfccc2faae9a31af5c81795863ed0a` |
| `#3f3b48e734` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=CNY;motor=bootstrap_est_filtrado;h=63;campo=n_efectivo | `3f3b48e734191025ef863ffedab31dd6101f2a184154081b2bffb87febc4c7c8` |
| `#fc3502fd9d` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=126;campo=cobertura | `fc3502fd9ddb454ce21060667dfdac0c67acf60e2fab34d2ddac577f9cab888d` |
| `#ee75eba108` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=126;campo=ic_inf | `ee75eba108d1e5fb02a068d3a1f0d2f23e78903655540bbd3fd0e893b3de3210` |
| `#bde8be7a3a` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=126;campo=ic_sup | `bde8be7a3ae5dd8b321bb1c66733e7d92e8c55009287736c9aca45c83d6eff21` |
| `#8d024c17f9` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=126;campo=n_efectivo | `8d024c17f9567109e00859fbbff9b0f7e3c143c12106a34e84f53f71d0eb8cfc` |
| `#cfb17b8cb7` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=1;campo=cobertura | `cfb17b8cb7757fad142899bf764d0acdb39aecb488654fead5e791046d3be96e` |
| `#19cf2f8ea0` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=1;campo=ic_inf | `19cf2f8ea0ce1fec3f4233d6ba7f4771c35aa7fa5478343e8ecdd5dd6778aee8` |
| `#26c97083eb` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=1;campo=ic_sup | `26c97083ebbb715596c525ed95986baf5db1951286e6d06a199de6083eb26f11` |
| `#86443b8faf` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=1;campo=n_efectivo | `86443b8faf9becc81b1676fe25785948d93a375cb565a287b8f3aa7d5e0ef1de` |
| `#afd7539a5c` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=21;campo=cobertura | `afd7539a5cd87ac9b1a00174fb9cee7438ea40bfdaee89d4bb3f2c11d5d8fc5a` |
| `#dc3f16d3a9` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=21;campo=ic_inf | `dc3f16d3a9da1369ecf0d4adf363dfdb877e9ccd034832dc55429f49e607fdd7` |
| `#03b2ba9e1d` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=21;campo=ic_sup | `03b2ba9e1d96a238755032e5a333e44f030b6a37980484f0a1e8930ea63887f2` |
| `#60046e6f70` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=21;campo=n_efectivo | `60046e6f703ddc18107f34fa1307fb3956e45731e3e753033939895793fbf53e` |
| `#9049fcce42` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=252;campo=cobertura | `9049fcce4210edd214a37590660d6a16bbb53ec53c8230a1d356cff23db9364b` |
| `#9eb4df851b` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=252;campo=ic_inf | `9eb4df851b264ddae2f5ec46b44746f663810912a97f01c8afd8c119b81fe948` |
| `#0711482f84` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=252;campo=ic_sup | `0711482f844f7921c491d9c6a55a0c177323b2054bba7ae14a3e6fe8cd4df1aa` |
| `#923aad2ae1` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=252;campo=n_efectivo | `923aad2ae1bc2a3f8e0cf3c22299b643816be565def6cb07cd1e68bd2fef155f` |
| `#281a515c43` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=5;campo=cobertura | `281a515c43b9847b9e035ef4dd5af19498e4bca29e306de0fa793f37670dea4d` |
| `#7d44a58d6b` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=5;campo=ic_inf | `7d44a58d6bfff7f74423bbfd1a5faad844816afaa9e2c89737dec939737e30af` |
| `#592050a44b` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=5;campo=ic_sup | `592050a44b6d89f8962dd5fd18dbf208ffb965d389682849843cb6737af571c8` |
| `#a257022cd6` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=5;campo=n_efectivo | `a257022cd6b38faf38526c107a99b521d13729d0f938ae982d39b80b9b80206d` |
| `#b530e4f2c7` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=63;campo=cobertura | `b530e4f2c7d323000e7368f905c5b29ec704a65628af62fab323d486b279ec72` |
| `#97dafa949d` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=63;campo=ic_inf | `97dafa949d1e73f33e1f83ad6b8fb05606e838f9222b7af945d89441886eb926` |
| `#078b1bbc70` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=63;campo=ic_sup | `078b1bbc7096dbf660db0175c95d8f64649fbbfdee9eb0c9593c5819144a193d` |
| `#1816bfe89d` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=EUR;motor=bootstrap_est_filtrado;h=63;campo=n_efectivo | `1816bfe89d851152fb34e940f15ac3d2d70189baeb65417d16ec38d6e3b5ead4` |
| `#c5210f8ad6` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=126;campo=cobertura | `c5210f8ad6116e567b1c0b24bec79f0e7cc07a1f5e59da9922e9b4c93ff5847d` |
| `#a38c3af9a1` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=126;campo=ic_inf | `a38c3af9a151145b161caee747210a3e460c2542f54154742d7194f44aad8428` |
| `#4d1bf35625` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=126;campo=ic_sup | `4d1bf35625be8d37176a97cd27a2592039586ec2adaf81121465c58130562777` |
| `#881e55e7b6` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=126;campo=n_efectivo | `881e55e7b66bbb0587a0875032ebdc5612ca2fab13b7be4622b4c058fde6ece1` |
| `#d7afc1a215` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=1;campo=cobertura | `d7afc1a21573c29e8e803ab211d05a241bdc3b6bb25ff61e94fdc3651822fbb2` |
| `#7c784002e9` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=1;campo=ic_inf | `7c784002e9d42de17d74757735f413583437d343d25bdaa0c620b8d7a907585d` |
| `#0273dd5541` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=1;campo=ic_sup | `0273dd554105e8465e4c38f6ad3266092c8f758fcd0a6c6563b8c47888afe024` |
| `#1f82000e54` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=1;campo=n_efectivo | `1f82000e54b723855c60a2bdb557b3cea912cfe2bbd848188711923d59de17db` |
| `#b9a017f8e6` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=21;campo=cobertura | `b9a017f8e6cb406430ea6711ec3461959171c45b4918a116784c2fdc24a811c4` |
| `#f061ad2adf` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=21;campo=ic_inf | `f061ad2adfaaaae5647e30ee6501b7a098b125b5d2588e1d9c48334b74b14432` |
| `#47727cc31e` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=21;campo=ic_sup | `47727cc31ef3c1605da1a15aaa6d987521dd01e81b599d862365f2b9cbbe0086` |
| `#6d72c3e3c8` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=21;campo=n_efectivo | `6d72c3e3c863332aaedee8638c64df452396834b8eb9ff655af2d94093c01880` |
| `#96d35bb6d3` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=252;campo=cobertura | `96d35bb6d36dccf2a57e8b77b7872f13e026409abca6cf23d607586d26a497c2` |
| `#28c6a570b8` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=252;campo=ic_inf | `28c6a570b8a333f29d595168d07f1d6ec3a1f1ec12c50f63dee42e6c94903a47` |
| `#d637ecc8ed` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=252;campo=ic_sup | `d637ecc8edc083ad4444d5948321807cea786725f1caca5ae1345716f9b7e8a0` |
| `#4db2a0eee7` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=252;campo=n_efectivo | `4db2a0eee7bcf559162de93d93ec9fb44f67afc294dc8697c3b591536777f292` |
| `#894ec3fbff` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=5;campo=cobertura | `894ec3fbff074521a3f9aa07422716805cc450d60f4b7a712f1d01deade9f258` |
| `#ba552394ab` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=5;campo=ic_inf | `ba552394ab01c9011e3854f9d8f69bca48be5cc50d3dbbd669d4c3e7c7812332` |
| `#3cc530bf0b` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=5;campo=ic_sup | `3cc530bf0b9be95f611e448580bc7c5e91d7acf3cdeb9a961f6c0b2de5425efc` |
| `#e0601d07b4` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=5;campo=n_efectivo | `e0601d07b40e776e228399f82a9b67d6ee7dca62373bb9e4a4d3ae9f8349d5c1` |
| `#8fedd3bb9c` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=63;campo=cobertura | `8fedd3bb9c10952bc808553098d2d5bc6989e33b9718f5f55e196e5924386322` |
| `#f4f0b1e1f8` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=63;campo=ic_inf | `f4f0b1e1f87c3fef4801eb0d24cb63ce78ce4a7972c0a21999288dc68d54d1cd` |
| `#45592a0afb` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=63;campo=ic_sup | `45592a0afb8448651d0c44863757c067acd86aa1157b8eb01732a487916e4c9e` |
| `#7fb6fe0f34` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=JPY;motor=bootstrap_est_filtrado;h=63;campo=n_efectivo | `7fb6fe0f345adef83b03faa81710dd06c61c35c7b1c3f34fc1ae1a1cee650f68` |
| `#1f7ac42264` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=126;campo=cobertura | `1f7ac422645de0b51abf21c4d88409d32d2fbadcbdbe0d5057a01ffe4d7b953f` |
| `#ae3a376f8c` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=126;campo=ic_inf | `ae3a376f8c2395c17553af39bc070f31d982d17c1e24212886eda39b1b5abd74` |
| `#f4480c7724` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=126;campo=ic_sup | `f4480c772481d7e33443b06d45ac504207a58725315c9c0f85fcb83dc19a2dcd` |
| `#b582c0bcf0` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=126;campo=n_efectivo | `b582c0bcf06bf073c5f97214fe4a5f4ae05aac6d6b6cee47f22acf19e11eb746` |
| `#65c45d7fa5` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=1;campo=cobertura | `65c45d7fa527698cd2f8e921b9395fe34c289ae12f997e8998bd53d3920cb535` |
| `#636c40e2af` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=1;campo=ic_inf | `636c40e2afe63a6bf5a82bf3c765c5886bbd2410727b88597db1a962bc385ca9` |
| `#81ade39f74` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=1;campo=ic_sup | `81ade39f740c7a9900f665e77c00654f9dad0a84a07cddabd363997422c032d0` |
| `#80f93b7254` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=1;campo=n_efectivo | `80f93b7254b7feb9357bc48c62a5baa7a8bc5625034d6bf38b63148c25484ee7` |
| `#8f9af5effa` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=21;campo=cobertura | `8f9af5effacc587bef24b6de2e5c150aaf9aed64c63737d53d8d23c7553347fc` |
| `#fbb73072df` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=21;campo=ic_inf | `fbb73072df4bad8117e6d9648c45a3713962b4c9ed26483a197b9b61ffe4b3f7` |
| `#73a783e8a0` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=21;campo=ic_sup | `73a783e8a04e9374f25da1747a7ed6d685ac68e416f9b25b79a5d27e46f9bdd2` |
| `#c358e92fe9` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=21;campo=n_efectivo | `c358e92fe9abf0fd248d02d8dcce9f73a61cec2f98cc2f80e195e67e5c1cefc7` |
| `#7c270af984` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=252;campo=cobertura | `7c270af9846d0895fd87244c0bd46b305bb88da4a1f57fbd943b734c7cb35594` |
| `#319b6cf7ea` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=252;campo=ic_inf | `319b6cf7eabf41aae0e42a8363d2aa65c67549494974559930f7d948b4769b5d` |
| `#121cf02fd1` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=252;campo=ic_sup | `121cf02fd19417c82ecdcbacf4f38ec665401fb8c809578ef4e77f3b3a8b9107` |
| `#f6463caabc` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=252;campo=n_efectivo | `f6463caabc3568f5b40a7322d830eb904d9b413f171cbd3b31062428acb069df` |
| `#044071fd00` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=5;campo=cobertura | `044071fd00a92079f3b0cc02e00ed0ce33f8de7953cd1863b93818a10cfb5b55` |
| `#86872ba06d` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=5;campo=ic_inf | `86872ba06d4c3be7253382887b72842e0b88c96bcbb7f4cac5f34279b0e36fd6` |
| `#d2a1c7bb76` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=5;campo=ic_sup | `d2a1c7bb7644f382d511371de41006086857eef32e1fb4fb98aa1b66066b5113` |
| `#f8f7128535` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=5;campo=n_efectivo | `f8f7128535b35dbfd544e34d86fd15f3cf3a3eb5b759f33293961723064b9b34` |
| `#f7629582a5` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=63;campo=cobertura | `f7629582a53d049bdbda8db3d575d8acf1040becddaacbb9b3fc13498027c992` |
| `#81a5b8bd84` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=63;campo=ic_inf | `81a5b8bd84da87fc6d5876dc2fbcc5ed8dc3d9f5d44872aa04aff42ccd12449d` |
| `#63ed09545c` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=63;campo=ic_sup | `63ed09545c8d9fd826ee402a5c1000c6b63ece1fad314dcd54740c7b57d4c631` |
| `#6f843378e6` | dato | respaldo/prueba_multidivisa.json#cobertura;divisa=MXN;motor=bootstrap_est_filtrado;h=63;campo=n_efectivo | `6f843378e65a16f991082d2650279e371d048c1da32058ef02d05aa343b9cb97` |
| `#a3a9bd960a` | dato | respaldo/prueba_multidivisa.json#confirmatorias;divisa=BRL;motor=bootstrap_est_filtrado;h=1;campo=p_holm | `a3a9bd960ad5b9fbbb672145ddef42ed86afe214347f9341b2c511668779e1da` |
| `#a7c113b92c` | dato | respaldo/prueba_multidivisa.json#confirmatorias;divisa=BRL;motor=bootstrap_est_filtrado;h=1;campo=relativo | `a7c113b92c025f1fe773e10d65cd98c0eeda97e213f33e1a6a3a596e47e42cfd` |
| `#e7379b4171` | dato | respaldo/prueba_multidivisa.json#confirmatorias;divisa=CHF;motor=bootstrap_est_filtrado;h=1;campo=p_holm | `e7379b4171ad0d3c7244cfe9f75f40ab1e765089d58babac653d7ec41059d15a` |
| `#e14f242c7d` | dato | respaldo/prueba_multidivisa.json#confirmatorias;divisa=CHF;motor=bootstrap_est_filtrado;h=1;campo=relativo | `e14f242c7dd4ac4f7784724d010cfaefb9ef88a28a57f6c98a04a93a73c1a450` |
| `#764f18f680` | dato | respaldo/prueba_multidivisa.json#confirmatorias;divisa=CNY;motor=bootstrap_est_filtrado;h=1;campo=p_holm | `764f18f6800eeec3849970faf6b8d5d8950f8b75d4f9eafe20228edf514a500a` |
| `#6d742321be` | dato | respaldo/prueba_multidivisa.json#confirmatorias;divisa=CNY;motor=bootstrap_est_filtrado;h=1;campo=relativo | `6d742321bebf1e619ba4df0f34aaf4768c87b535c2ee64a6387212f1fc898eb3` |
| `#67bbe4a49f` | dato | respaldo/prueba_multidivisa.json#confirmatorias;divisa=EUR;motor=bootstrap_est_filtrado;h=1;campo=p_holm | `67bbe4a49ff78de1ebcf4621571865d1b46ce93ffadaef7462c399a898a53c2f` |
| `#6c1651ce1a` | dato | respaldo/prueba_multidivisa.json#confirmatorias;divisa=EUR;motor=bootstrap_est_filtrado;h=1;campo=relativo | `6c1651ce1a1015e58ed7d8e8864bab9ba5885e3b900866a5cd4581f7da8b2acf` |
| `#90f14b9508` | dato | respaldo/prueba_multidivisa.json#confirmatorias;divisa=JPY;motor=bootstrap_est_filtrado;h=1;campo=p_holm | `90f14b9508d9cc91bc15cdf52e39bfb9a0cc25bac95976d487fdc5032cf895d6` |
| `#8218c89fb7` | dato | respaldo/prueba_multidivisa.json#confirmatorias;divisa=JPY;motor=bootstrap_est_filtrado;h=1;campo=relativo | `8218c89fb727ab537d753acf34208bbf16729b7813651568daedaaaff2801db8` |
| `#62e7d2d091` | dato | respaldo/prueba_multidivisa.json#confirmatorias;divisa=MXN;motor=bootstrap_est_filtrado;h=1;campo=p_holm | `62e7d2d09130e1b3d4ca15827b48ccdfcc9fa1a8599d5ce4950508f649eb5c0e` |
| `#cd3cb48ca0` | dato | respaldo/prueba_multidivisa.json#confirmatorias;divisa=MXN;motor=bootstrap_est_filtrado;h=1;campo=relativo | `cd3cb48ca0dc8fe51098138b1ff763727e134e69153945da2005ea0365df31ad` |
