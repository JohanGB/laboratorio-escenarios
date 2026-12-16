# Evaluación retrospectiva multidivisa (Vektor FX, M3; una sola corrida, prerregistrada)

No es asesoría financiera; los rangos describen incertidumbre estadística, no promesas.

Distribuciones de pronóstico del rendimiento logarítmico de X/COP (pesos por unidad de la divisa) para EUR, MXN, JPY, CNY, CHF, BRL.

## Declaraciones

- **Evaluación retrospectiva parcialmente vista**: la TRM del periodo ya se conocía y de las divisas nuevas se vieron los datos listados en la sección 1 del prerregistro multidivisa (docs/prerregistro_multidivisa.md).
- X/COP = TRM × (USD por X): la mitad de cada cruce es la TRM de 2020 en adelante, ya vista entera en el análisis exploratorio, el caso «compra de dólares» y la prueba final.
- USD/COP no se reevalúa aquí: su prueba final ya se hizo (reports/prueba_final.md) y su conclusión no se reinterpreta.
- Estos datos no se usaron para elegir ni ajustar ningún modelo. Este reporte contiene exactamente lo fijado en el prerregistro multidivisa; cualquier cálculo posterior es «análisis posterior (no confirmatorio)».
- Hash del código: a05d374c529d7a052e5ce31c73481e4217344ca9c46ec78447ec2f5285725c40. Hash de entorno: c9bf08d435a49a2c. Hash de divisas.csv: ee33ad13dbe1055f.

## Pruebas confirmatorias (familia de seis, h = 1)

Una hipótesis por divisa, fijada antes de abrir los datos: `lightgbm_cuantiles` tiene menor CRPS que `sim_hist_pond` a 1 día. Diebold-Mariano unilateral (HAC, corrección HLN); las seis forman una familia y se ajustan por Holm. **Éxito** = CRPS menor y p de Holm < 0,05. Cualquier otro resultado es «no confirmado».

| divisa | CRPS | CRPS base | CRPS/base | t (HLN) | p | p (Holm) | n | resultado |
|---|---|---|---|---|---|---|---|---|
| EUR | 0.4352 | 0.4407 | 0.987 | -2.37 | 0.009 | 0.045 | 1557 | **ÉXITO** |
| MXN | 0.4464 | 0.4494 | 0.993 | -1.36 | 0.088 | 0.088 | 1557 | **no confirmado** |
| JPY | 0.5226 | 0.5292 | 0.988 | -2.28 | 0.012 | 0.045 | 1557 | **ÉXITO** |
| CNY | 0.4350 | 0.4446 | 0.979 | -3.61 | <0,001 | <0,001 | 1557 | **ÉXITO** |
| CHF | 0.4627 | 0.4682 | 0.988 | -2.30 | 0.011 | 0.045 | 1557 | **ÉXITO** |
| BRL | 0.5093 | 0.5138 | 0.991 | -2.28 | 0.011 | 0.045 | 1557 | **ÉXITO** |

«Éxito» solo dice que el error promedio fue menor; no dice nada de las colas. Lo escrito antes de abrir los datos: éxito plausible en MXN y BRL; EUR, CHF y JPY (reserva o refugio) pueden no confirmar; CNY se parece a la TRM. Un resultado mixto no es un fracaso.

## Motor conjunto: cobertura de la canasta (descriptiva)

Canasta fija en pesos (0.333 USD, 0.333 EUR, 0.333 MXN), comprada en cada origen y sin rebalanceo. Cobertura del intervalo del 95 % (y del 90 %) del rendimiento a 21 y 63 días, en cada origen común desde 2020-01-01, con 10.000 trayectorias por origen. Intervalo binomial exacto con **n efectivo = n/h**. No hay aprobado ni rechazado; a 63 días la advertencia de pocas ventanas va siempre.

| variante | h | cobertura 95 % | cobertura 90 % | n | n efectivo | IC 95 % (n ef.) | compatible con 0,95 | advertencia |
|---|---|---|---|---|---|---|---|---|
| filtrada | 21 | 0.969 | 0.930 | 1557 | 74 | 0.91 – 1.00 | sí | no hace falta |
| filtrada | 63 | 0.974 | 0.955 | 1557 | 25 | 0.80 – 1.00 | sí | **siempre** (n ef. = 25) |
| sin filtrar | 21 | 0.927 | 0.862 | 1557 | 74 | 0.85 – 0.98 | sí | no hace falta |
| sin filtrar | 63 | 0.930 | 0.871 | 1557 | 25 | 0.74 – 0.99 | sí | **siempre** (n ef. = 25) |
| filtrada, bloque mediana | 21 | 0.965 | 0.922 | 1557 | 74 | 0.89 – 0.99 | sí | no hace falta |
| filtrada, bloque mediana | 63 | 0.970 | 0.947 | 1557 | 25 | 0.80 – 1.00 | sí | **siempre** (n ef. = 25) |

Variantes: «filtrada» = `bootstrap_est_filtrado` con bloque «trm»; «sin filtrar» = `bootstrap_est` con bloque «trm»; «filtrada, bloque mediana» = `bootstrap_est_filtrado` con bloque «mediana». La filtrada es la principal; las otras dos son sensibilidad y no cambian nada.

## EUR/COP (descriptivo)

### EUR, h = 1

| modelo | CRPS | CRPS/sim_hist_pond | cob90 | cob95 | cob98 |
|---|---|---|---|---|---|
| lightgbm_cuantiles | 0.4352 | 0.987 | 0.891 | 0.943 | 0.971 |
| gjr_t | 0.4364 | 0.990 | 0.895 | 0.945 | 0.977 |
| bootstrap_est_filtrado | 0.4380 | 0.994 | 0.900 | 0.949 | 0.982 |
| ewma_0.94 | 0.4384 | 0.995 | 0.897 | 0.940 | 0.967 |
| bootstrap_est | 0.4405 | 1.000 | 0.900 | 0.944 | 0.977 |
| sim_hist_pond | 0.4407 | 1.000 | 0.894 | 0.943 | 0.976 |
| caminata_aleatoria | 0.4413 | 1.001 | 0.914 | 0.942 | 0.967 |

Por episodio:

| modelo | CRPS normal | cob95 normal | CRPS covid_2020 | cob95 covid_2020 | CRPS estres_2022 | cob95 estres_2022 |
|---|---|---|---|---|---|---|
| bootstrap_est | 0.4065 | 0.960 | 0.7315 | 0.826 | 0.5865 | 0.863 |
| bootstrap_est_filtrado | 0.4060 | 0.949 | 0.7143 | 0.930 | 0.5739 | 0.964 |
| caminata_aleatoria | 0.4083 | 0.957 | 0.7246 | 0.826 | 0.5820 | 0.863 |
| ewma_0.94 | 0.4060 | 0.939 | 0.7160 | 0.930 | 0.5769 | 0.950 |
| gjr_t | 0.4051 | 0.949 | 0.6990 | 0.907 | 0.5738 | 0.935 |
| lightgbm_cuantiles | 0.4031 | 0.942 | 0.7106 | 0.930 | 0.5717 | 0.964 |
| sim_hist_pond | 0.4064 | 0.953 | 0.7379 | 0.860 | 0.5856 | 0.899 |

n por grupo: normal = 1332, covid_2020 = 86, estres_2022 = 139

### EUR, h = 5

| modelo | CRPS | CRPS/sim_hist_pond | cob90 | cob95 | cob98 |
|---|---|---|---|---|---|
| gjr_t | 1.0744 | 0.992 | 0.872 | 0.931 | 0.967 |
| caminata_aleatoria | 1.0749 | 0.992 | 0.888 | 0.929 | 0.966 |
| ewma_0.94 | 1.0761 | 0.993 | 0.867 | 0.918 | 0.956 |
| bootstrap_est_filtrado | 1.0763 | 0.993 | 0.904 | 0.947 | 0.974 |
| bootstrap_est | 1.0764 | 0.993 | 0.894 | 0.945 | 0.981 |
| sim_hist_pond | 1.0835 | 1.000 | 0.891 | 0.942 | 0.969 |
| lightgbm_cuantiles | 1.0922 | 1.008 | 0.879 | 0.931 | 0.961 |

Por episodio:

| modelo | CRPS normal | cob95 normal | CRPS covid_2020 | cob95 covid_2020 | CRPS estres_2022 | cob95 estres_2022 |
|---|---|---|---|---|---|---|
| bootstrap_est | 0.9960 | 0.959 | 1.8775 | 0.826 | 1.3506 | 0.885 |
| bootstrap_est_filtrado | 0.9954 | 0.949 | 1.8963 | 0.895 | 1.3435 | 0.957 |
| caminata_aleatoria | 0.9931 | 0.947 | 1.8768 | 0.791 | 1.3628 | 0.849 |
| ewma_0.94 | 0.9939 | 0.922 | 1.8954 | 0.860 | 1.3567 | 0.921 |
| gjr_t | 0.9939 | 0.936 | 1.8727 | 0.860 | 1.3521 | 0.921 |
| lightgbm_cuantiles | 1.0119 | 0.935 | 1.8547 | 0.860 | 1.3901 | 0.935 |
| sim_hist_pond | 1.0018 | 0.954 | 1.9157 | 0.802 | 1.3517 | 0.906 |

n por grupo: normal = 1332, covid_2020 = 86, estres_2022 = 139

### EUR, h = 21

| modelo | CRPS | CRPS/sim_hist_pond | cob90 | cob95 | cob98 |
|---|---|---|---|---|---|
| caminata_aleatoria | 2.1957 | 0.959 | 0.887 | 0.918 | 0.952 |
| bootstrap_est | 2.1997 | 0.961 | 0.898 | 0.938 | 0.958 |
| gjr_t | 2.2039 | 0.962 | 0.863 | 0.915 | 0.960 |
| ewma_0.94 | 2.2226 | 0.971 | 0.855 | 0.902 | 0.945 |
| bootstrap_est_filtrado | 2.2353 | 0.976 | 0.897 | 0.945 | 0.967 |
| sim_hist_pond | 2.2900 | 1.000 | 0.848 | 0.899 | 0.927 |
| lightgbm_cuantiles | 2.3553 | 1.029 | 0.857 | 0.896 | 0.941 |

Por episodio:

| modelo | CRPS normal | cob95 normal | CRPS covid_2020 | cob95 covid_2020 | CRPS estres_2022 | cob95 estres_2022 |
|---|---|---|---|---|---|---|
| bootstrap_est | 2.0499 | 0.951 | 3.2691 | 0.860 | 2.9737 | 0.856 |
| bootstrap_est_filtrado | 2.0657 | 0.956 | 3.6210 | 0.872 | 3.0036 | 0.892 |
| caminata_aleatoria | 2.0352 | 0.938 | 3.2810 | 0.849 | 3.0620 | 0.770 |
| ewma_0.94 | 2.0413 | 0.911 | 3.5746 | 0.872 | 3.1240 | 0.835 |
| gjr_t | 2.0314 | 0.927 | 3.4131 | 0.872 | 3.1094 | 0.827 |
| lightgbm_cuantiles | 2.1676 | 0.906 | 3.2512 | 0.872 | 3.5999 | 0.813 |
| sim_hist_pond | 2.1149 | 0.920 | 3.5871 | 0.756 | 3.1662 | 0.791 |

n por grupo: normal = 1332, covid_2020 = 86, estres_2022 = 139

### EUR, h = 63

| modelo | CRPS | CRPS/sim_hist_pond | cob90 | cob95 | cob98 |
|---|---|---|---|---|---|
| caminata_aleatoria | 3.6960 | 0.881 | 0.884 | 0.927 | 0.969 |
| gjr_t | 3.7180 | 0.886 | 0.866 | 0.929 | 0.963 |
| bootstrap_est | 3.7508 | 0.894 | 0.894 | 0.938 | 0.961 |
| ewma_0.94 | 3.7721 | 0.899 | 0.847 | 0.911 | 0.945 |
| bootstrap_est_filtrado | 3.8090 | 0.908 | 0.915 | 0.956 | 0.978 |
| sim_hist_pond | 4.1960 | 1.000 | 0.766 | 0.825 | 0.880 |
| lightgbm_cuantiles | 4.3488 | 1.036 | 0.789 | 0.851 | 0.915 |

Por episodio:

| modelo | CRPS normal | cob95 normal | CRPS covid_2020 | cob95 covid_2020 | CRPS estres_2022 | cob95 estres_2022 |
|---|---|---|---|---|---|---|
| bootstrap_est | 3.6455 | 0.932 | 3.3692 | 1.000 | 4.9959 | 0.957 |
| bootstrap_est_filtrado | 3.7198 | 0.953 | 3.6847 | 1.000 | 4.7417 | 0.957 |
| caminata_aleatoria | 3.5348 | 0.941 | 3.4378 | 1.000 | 5.4004 | 0.741 |
| ewma_0.94 | 3.5904 | 0.911 | 4.0052 | 0.953 | 5.3689 | 0.878 |
| gjr_t | 3.5356 | 0.932 | 3.6556 | 1.000 | 5.5040 | 0.856 |
| lightgbm_cuantiles | 4.0022 | 0.868 | 4.1096 | 0.930 | 7.8187 | 0.640 |
| sim_hist_pond | 4.0996 | 0.848 | 3.2347 | 0.791 | 5.7151 | 0.626 |

n por grupo: normal = 1332, covid_2020 = 86, estres_2022 = 139

### EUR: VaR al 95 % y 99 % en ambas colas, h = 1 (Kupiec y Christoffersen)

Cola inf = caída de la divisa frente al peso; sup = alza.

| modelo | cola | tasa | p_uc | p_ind | p_cc |
|---|---|---|---|---|---|
| bootstrap_est | inf 1 % | 0.0103 | 0.913 | 0.564 | 0.842 |
| bootstrap_est | inf 5 % | 0.0488 | 0.829 | 0.877 | 0.965 |
| bootstrap_est | sup 5 % | 0.0507 | 0.894 | <0,001 | 0.002 |
| bootstrap_est | sup 1 % | 0.0128 | 0.280 | 0.256 | 0.293 |
| bootstrap_est_filtrado | inf 1 % | 0.0071 | 0.219 | 0.692 | 0.435 |
| bootstrap_est_filtrado | inf 5 % | 0.0450 | 0.353 | 0.047 | 0.090 |
| bootstrap_est_filtrado | sup 5 % | 0.0546 | 0.412 | 0.055 | 0.113 |
| bootstrap_est_filtrado | sup 1 % | 0.0109 | 0.720 | 0.540 | 0.777 |
| caminata_aleatoria | inf 1 % | 0.0109 | 0.720 | 0.540 | 0.777 |
| caminata_aleatoria | inf 5 % | 0.0385 | 0.031 | 0.292 | 0.056 |
| caminata_aleatoria | sup 5 % | 0.0475 | 0.652 | <0,001 | <0,001 |
| caminata_aleatoria | sup 1 % | 0.0218 | <0,001 | <0,001 | <0,001 |
| ewma_0.94 | inf 1 % | 0.0103 | 0.913 | 0.564 | 0.842 |
| ewma_0.94 | inf 5 % | 0.0456 | 0.419 | 0.054 | 0.113 |
| ewma_0.94 | sup 5 % | 0.0572 | 0.204 | 0.038 | 0.052 |
| ewma_0.94 | sup 1 % | 0.0225 | <0,001 | 0.007 | <0,001 |
| gjr_t | inf 1 % | 0.0083 | 0.500 | 0.640 | 0.714 |
| gjr_t | inf 5 % | 0.0456 | 0.419 | 0.888 | 0.714 |
| gjr_t | sup 5 % | 0.0597 | 0.087 | 0.010 | 0.009 |
| gjr_t | sup 1 % | 0.0148 | 0.077 | 0.406 | 0.149 |
| lightgbm_cuantiles | inf 1 % | 0.0103 | 0.913 | 0.564 | 0.842 |
| lightgbm_cuantiles | inf 5 % | 0.0520 | 0.716 | 0.695 | 0.867 |
| lightgbm_cuantiles | sup 5 % | 0.0565 | 0.247 | 0.991 | 0.512 |
| lightgbm_cuantiles | sup 1 % | 0.0186 | 0.002 | 0.294 | 0.005 |
| sim_hist_pond | inf 1 % | 0.0109 | 0.720 | 0.540 | 0.777 |
| sim_hist_pond | inf 5 % | 0.0539 | 0.480 | 0.486 | 0.611 |
| sim_hist_pond | sup 5 % | 0.0520 | 0.716 | 0.003 | 0.012 |
| sim_hist_pond | sup 1 % | 0.0128 | 0.280 | 0.025 | 0.045 |

### Model Confidence Set (α = 0,10)

Conjunto de modelos que, con 90 % de confianza, contiene al de menor CRPS esperado (Hansen, Lunde y Nason). Compara TODOS los modelos a la vez, líneas base incluidas, así que no premia al ganador de muchas pruebas por pares. Bootstrap estacionario, 5000 réplicas, bloque máx(2h, 10), estadístico de rango, semilla fija. p_mcs ≥ 0,10 ⇒ el modelo queda en el conjunto.

### h = 1

| modelo | CRPS | p_mcs | en el MCS |
|---|---|---|---|
| lightgbm_cuantiles | 0.4352 | 1.000 | **sí** |
| gjr_t | 0.4364 | 0.346 | **sí** |
| bootstrap_est_filtrado | 0.4380 | 0.083 | no |
| ewma_0.94 | 0.4384 | 0.048 | no |
| bootstrap_est | 0.4405 | 0.083 | no |
| sim_hist_pond | 0.4407 | 0.083 | no |
| caminata_aleatoria | 0.4413 | 0.058 | no |

Conjunto superior en h=1 (2 de 7, n = 1557, bloque 10): `lightgbm_cuantiles`, `gjr_t`.

### h = 5

| modelo | CRPS | p_mcs | en el MCS |
|---|---|---|---|
| gjr_t | 1.0744 | 1.000 | **sí** |
| caminata_aleatoria | 1.0749 | 0.907 | **sí** |
| ewma_0.94 | 1.0761 | 0.848 | **sí** |
| bootstrap_est_filtrado | 1.0763 | 0.883 | **sí** |
| bootstrap_est | 1.0764 | 0.797 | **sí** |
| sim_hist_pond | 1.0835 | 0.455 | **sí** |
| lightgbm_cuantiles | 1.0922 | 0.163 | **sí** |

Conjunto superior en h=5 (7 de 7, n = 1557, bloque 10): `gjr_t`, `caminata_aleatoria`, `ewma_0.94`, `bootstrap_est_filtrado`, `bootstrap_est`, `sim_hist_pond`, `lightgbm_cuantiles`.

### h = 21

| modelo | CRPS | p_mcs | en el MCS |
|---|---|---|---|
| caminata_aleatoria | 2.1957 | 1.000 | **sí** |
| bootstrap_est | 2.1997 | 0.744 | **sí** |
| gjr_t | 2.2039 | 0.744 | **sí** |
| ewma_0.94 | 2.2226 | 0.187 | **sí** |
| bootstrap_est_filtrado | 2.2353 | 0.208 | **sí** |
| sim_hist_pond | 2.2900 | 0.014 | no |
| lightgbm_cuantiles | 2.3553 | 0.079 | no |

Conjunto superior en h=21 (5 de 7, n = 1557, bloque 42): `caminata_aleatoria`, `bootstrap_est`, `gjr_t`, `ewma_0.94`, `bootstrap_est_filtrado`.

### h = 63

| modelo | CRPS | p_mcs | en el MCS |
|---|---|---|---|
| caminata_aleatoria | 3.6960 | 1.000 | **sí** |
| gjr_t | 3.7180 | 0.472 | **sí** |
| bootstrap_est | 3.7508 | 0.472 | **sí** |
| ewma_0.94 | 3.7721 | 0.443 | **sí** |
| bootstrap_est_filtrado | 3.8090 | 0.443 | **sí** |
| sim_hist_pond | 4.1960 | 0.054 | no |
| lightgbm_cuantiles | 4.3488 | 0.091 | no |

Conjunto superior en h=63 (5 de 7, n = 1557, bloque 126): `caminata_aleatoria`, `gjr_t`, `bootstrap_est`, `ewma_0.94`, `bootstrap_est_filtrado`.

### Semáforo de Basilea (VaR al 99 %, h = 1)

Excepciones en ventanas móviles de 250 observaciones: verde 0-4, amarillo 5-9, rojo 10 o más (esperadas 2,5). Porcentaje de ventanas en cada zona. Cola inferior = caída del dólar; superior = alza.

| modelo | cola | verde | amarillo | rojo | máx. excepciones | media por ventana |
|---|---|---|---|---|---|---|
| bootstrap_est | inferior | 87.5 % | 12.5 % | 0.0 % | 6 | 2.19 |
| bootstrap_est | superior | 77.0 % | 23.0 % | 0.0 % | 7 | 2.85 |
| bootstrap_est_filtrado | inferior | 100.0 % | 0.0 % | 0.0 % | 4 | 1.64 |
| bootstrap_est_filtrado | superior | 81.0 % | 19.0 % | 0.0 % | 6 | 2.74 |
| caminata_aleatoria | inferior | 87.5 % | 12.5 % | 0.0 % | 6 | 2.33 |
| caminata_aleatoria | superior | 53.4 % | 32.5 % | 14.1 % | 11 | 5.16 |
| ewma_0.94 | inferior | 95.4 % | 4.6 % | 0.0 % | 5 | 2.60 |
| ewma_0.94 | superior | 30.5 % | 65.7 % | 3.8 % | 11 | 5.58 |
| gjr_t | inferior | 100.0 % | 0.0 % | 0.0 % | 4 | 2.08 |
| gjr_t | superior | 61.2 % | 38.8 % | 0.0 % | 7 | 3.64 |
| lightgbm_cuantiles | inferior | 94.7 % | 5.3 % | 0.0 % | 5 | 2.50 |
| lightgbm_cuantiles | superior | 49.0 % | 51.0 % | 0.0 % | 9 | 4.66 |
| sim_hist_pond | inferior | 93.6 % | 6.4 % | 0.0 % | 5 | 2.28 |
| sim_hist_pond | superior | 86.6 % | 13.4 % | 0.0 % | 6 | 2.60 |

### Expected Shortfall al 97,5 % y prueba Z2 de Acerbi-Székely (h = 1)

ES = promedio de la cola de probabilidad 2,5 % de cada pronóstico (rejilla de 25 cuantiles pedida en la misma corrida). Z2 = 1 − Σ y·I/(T·α·ES): vale 0 si VaR y ES son correctos y es negativo si el riesgo de cola está subestimado. «exceso» = promedio de y/ES en los días de violación (1 = el ES acierta la magnitud). Umbral de referencia del artículo: Z2 < −0,70 rechaza al 5 %. No hay p-valor exacto (no se guardan las simulaciones completas).

| modelo | cola | violaciones | esperadas | exceso | Z2 | al 5 % |
|---|---|---|---|---|---|---|
| bootstrap_est | inferior | 37 | 38.9 | 1.004 | 0.046 | no rechaza |
| bootstrap_est | superior | 50 | 38.9 | 1.034 | -0.328 | no rechaza |
| bootstrap_est_filtrado | inferior | 32 | 38.9 | 1.088 | 0.106 | no rechaza |
| bootstrap_est_filtrado | superior | 47 | 38.9 | 1.014 | -0.224 | no rechaza |
| caminata_aleatoria | inferior | 35 | 38.9 | 1.111 | 0.001 | no rechaza |
| caminata_aleatoria | superior | 56 | 38.9 | 1.180 | -0.698 | no rechaza |
| ewma_0.94 | inferior | 38 | 38.9 | 1.109 | -0.083 | no rechaza |
| ewma_0.94 | superior | 56 | 38.9 | 1.155 | -0.661 | no rechaza |
| gjr_t | inferior | 31 | 38.9 | 1.062 | 0.154 | no rechaza |
| gjr_t | superior | 54 | 38.9 | 1.046 | -0.452 | no rechaza |
| sim_hist_pond | inferior | 46 | 38.9 | 1.037 | -0.226 | no rechaza |
| sim_hist_pond | superior | 43 | 38.9 | 1.038 | -0.146 | no rechaza |

ES «no aplica»:
- `lightgbm_cuantiles`: no aplica: entrena un modelo por nivel solo para los 11 niveles del protocolo; un cuantil del 0,25 % se apoyaría en muy pocas observaciones por nivel.

### Uniformidad del PIT

Ji-cuadrado sobre las 12 casillas que definen los 11 cuantiles (si el pronóstico está calibrado, cada casilla recibe su probabilidad nominal). A h = 1 es exacta; a h > 1 las observaciones se traslapan: se usa n efectivo = n/h, se fusionan casillas extremas con menos de 5 esperadas y el p-valor es **aproximado**. p < 0,05 rechaza la calibración.

| modelo | p (h=1) | p (h=5), aprox. | p (h=21), aprox. | p (h=63), aprox. |
|---|---|---|---|---|
| bootstrap_est | 0.133 | 0.982 | 0.970 | 0.892 |
| bootstrap_est_filtrado | 0.228 | 0.994 | 0.757 | 0.706 |
| caminata_aleatoria | <0,001 | 0.899 | 0.924 | 0.931 |
| ewma_0.94 | <0,001 | 0.431 | 0.951 | 0.897 |
| gjr_t | 0.064 | 0.577 | 0.978 | 0.905 |
| lightgbm_cuantiles | 0.060 | 0.883 | 0.925 | 0.324 |
| sim_hist_pond | 0.979 | 0.990 | 0.919 | 0.763 |

![PIT por casillas](figs/prueba_multidivisa_EUR_pit.png)

Figura: frecuencia observada sobre nominal por casilla, para el modelo de menor CRPS en cada horizonte. 1 = calibrado; barras extremas > 1 = colas subcubiertas.

### Acierto direccional (h = 1, diagnóstico)

Signo de la mediana pronosticada contra el signo del rendimiento observado (se descartan los ceros). Binomial: H0 acierto = 50 %. Pesaran-Timmermann (PT): descuenta el acierto que se logra por predecir siempre el signo más frecuente. Se reporta, no se optimiza. En los modelos de media cero que simulan, la mediana es ruido de simulación: su acierto ronda el 50 % por construcción. «no aplica» = mediana siempre cero o de un solo signo.

| modelo | acierto | n | p binomial | PT S | p PT |
|---|---|---|---|---|---|
| bootstrap_est | 51.8 % | 1557 | 0.156 | 0.72 | 0.237 |
| bootstrap_est_filtrado | 51.8 % | 1557 | 0.171 | 0.67 | 0.253 |
| caminata_aleatoria | no aplica | 0 | — | — | — |
| ewma_0.94 | no aplica | 0 | — | — | — |
| gjr_t | 51.8 % | 1557 | 0.156 | 1.55 | 0.061 |
| lightgbm_cuantiles | 52.5 % | 1557 | 0.054 | 1.73 | 0.042 |
| sim_hist_pond | 52.1 % | 1557 | 0.105 | -0.27 | 0.606 |

### Horizontes largos (h = 126 y 252): cobertura con n efectivo

Corrida aparte (runs/backtest_largo/). Los orígenes diarios se traslapan casi por completo: la evidencia equivale a n/h ventanas independientes. Se reporta la cobertura observada y el intervalo binomial exacto del 95 % con n efectivo. Es **descriptivo**: «compatible» solo dice que el nominal cae en un intervalo muy ancho. Sin MCS ni Diebold-Mariano a estos horizontes (N1).

| modelo | h | intervalo | cobertura | n | n efectivo | IC 95 % (n ef.) | compatible | CRPS (descr.) |
|---|---|---|---|---|---|---|---|---|
| bootstrap_est | 126 | 90 % | 0.933 | 1368 | 11 | 0.59 – 1.00 | sí | 4.778 |
| bootstrap_est | 126 | 95 % | 0.967 | 1368 | 11 | 0.72 – 1.00 | sí | 4.778 |
| bootstrap_est | 252 | 90 % | 0.863 | 1368 | 5 | 0.28 – 0.99 | sí | 6.653 |
| bootstrap_est | 252 | 95 % | 0.914 | 1368 | 5 | 0.48 – 1.00 | sí | 6.653 |
| bootstrap_est_filtrado | 126 | 90 % | 0.954 | 1368 | 11 | 0.59 – 1.00 | sí | 4.869 |
| bootstrap_est_filtrado | 126 | 95 % | 0.998 | 1368 | 11 | 0.72 – 1.00 | sí | 4.869 |
| bootstrap_est_filtrado | 252 | 90 % | 0.919 | 1368 | 5 | 0.48 – 1.00 | sí | 6.886 |
| bootstrap_est_filtrado | 252 | 95 % | 0.954 | 1368 | 5 | 0.48 – 1.00 | sí | 6.886 |
| caminata_aleatoria | 126 | 90 % | 0.906 | 1368 | 11 | 0.59 – 1.00 | sí | 4.705 |
| caminata_aleatoria | 126 | 95 % | 0.962 | 1368 | 11 | 0.72 – 1.00 | sí | 4.705 |
| caminata_aleatoria | 252 | 90 % | 0.932 | 1368 | 5 | 0.48 – 1.00 | sí | 6.257 |
| caminata_aleatoria | 252 | 95 % | 0.972 | 1368 | 5 | 0.48 – 1.00 | sí | 6.257 |
| ewma_0.94 | 126 | 90 % | 0.874 | 1368 | 11 | 0.59 – 1.00 | sí | 4.797 |
| ewma_0.94 | 126 | 95 % | 0.935 | 1368 | 11 | 0.59 – 1.00 | sí | 4.797 |
| ewma_0.94 | 252 | 90 % | 0.896 | 1368 | 5 | 0.28 – 0.99 | sí | 6.519 |
| ewma_0.94 | 252 | 95 % | 0.922 | 1368 | 5 | 0.48 – 1.00 | sí | 6.519 |
| gjr_t | 126 | 90 % | 0.903 | 1368 | 11 | 0.59 – 1.00 | sí | 4.709 |
| gjr_t | 126 | 95 % | 0.957 | 1368 | 11 | 0.72 – 1.00 | sí | 4.709 |
| gjr_t | 252 | 90 % | 0.914 | 1368 | 5 | 0.48 – 1.00 | sí | 6.273 |
| gjr_t | 252 | 95 % | 0.948 | 1368 | 5 | 0.48 – 1.00 | sí | 6.273 |
| sim_hist_pond | 126 | 90 % | 0.685 | 1368 | 11 | 0.39 – 0.94 | sí | 6.254 |
| sim_hist_pond | 126 | 95 % | 0.744 | 1368 | 11 | 0.39 – 0.94 | **no** | 6.254 |
| sim_hist_pond | 252 | 90 % | 0.649 | 1368 | 5 | 0.15 – 0.95 | sí | 8.107 |
| sim_hist_pond | 252 | 95 % | 0.693 | 1368 | 5 | 0.15 – 0.95 | **no** | 8.107 |

## MXN/COP (descriptivo)

### MXN, h = 1

| modelo | CRPS | CRPS/sim_hist_pond | cob90 | cob95 | cob98 |
|---|---|---|---|---|---|
| lightgbm_cuantiles | 0.4464 | 0.993 | 0.875 | 0.932 | 0.974 |
| gjr_t | 0.4469 | 0.994 | 0.881 | 0.943 | 0.976 |
| ewma_0.94 | 0.4472 | 0.995 | 0.893 | 0.942 | 0.969 |
| bootstrap_est_filtrado | 0.4473 | 0.995 | 0.893 | 0.954 | 0.980 |
| sim_hist_pond | 0.4494 | 1.000 | 0.888 | 0.945 | 0.978 |
| bootstrap_est | 0.4532 | 1.008 | 0.857 | 0.943 | 0.977 |
| caminata_aleatoria | 0.4540 | 1.010 | 0.945 | 0.965 | 0.979 |

Por episodio:

| modelo | CRPS normal | cob95 normal | CRPS covid_2020 | cob95 covid_2020 | CRPS estres_2022 | cob95 estres_2022 |
|---|---|---|---|---|---|---|
| bootstrap_est | 0.4248 | 0.956 | 0.6896 | 0.837 | 0.5785 | 0.885 |
| bootstrap_est_filtrado | 0.4220 | 0.954 | 0.6640 | 0.942 | 0.5553 | 0.957 |
| caminata_aleatoria | 0.4293 | 0.974 | 0.6672 | 0.872 | 0.5587 | 0.928 |
| ewma_0.94 | 0.4216 | 0.942 | 0.6642 | 0.930 | 0.5573 | 0.942 |
| gjr_t | 0.4225 | 0.944 | 0.6485 | 0.942 | 0.5558 | 0.935 |
| lightgbm_cuantiles | 0.4213 | 0.932 | 0.6663 | 0.919 | 0.5503 | 0.942 |
| sim_hist_pond | 0.4218 | 0.955 | 0.6927 | 0.849 | 0.5632 | 0.914 |

n por grupo: normal = 1332, covid_2020 = 86, estres_2022 = 139

### MXN, h = 5

| modelo | CRPS | CRPS/sim_hist_pond | cob90 | cob95 | cob98 |
|---|---|---|---|---|---|
| bootstrap_est_filtrado | 1.0509 | 0.992 | 0.913 | 0.960 | 0.985 |
| ewma_0.94 | 1.0509 | 0.992 | 0.878 | 0.927 | 0.965 |
| gjr_t | 1.0546 | 0.996 | 0.863 | 0.930 | 0.968 |
| caminata_aleatoria | 1.0555 | 0.996 | 0.929 | 0.967 | 0.983 |
| sim_hist_pond | 1.0594 | 1.000 | 0.884 | 0.941 | 0.970 |
| bootstrap_est | 1.0601 | 1.001 | 0.863 | 0.940 | 0.981 |
| lightgbm_cuantiles | 1.0626 | 1.003 | 0.877 | 0.927 | 0.966 |

Por episodio:

| modelo | CRPS normal | cob95 normal | CRPS covid_2020 | cob95 covid_2020 | CRPS estres_2022 | cob95 estres_2022 |
|---|---|---|---|---|---|---|
| bootstrap_est | 0.9959 | 0.953 | 1.2585 | 0.895 | 1.5531 | 0.835 |
| bootstrap_est_filtrado | 0.9906 | 0.965 | 1.2873 | 0.965 | 1.4828 | 0.906 |
| caminata_aleatoria | 0.9975 | 0.980 | 1.2371 | 0.919 | 1.4990 | 0.878 |
| ewma_0.94 | 0.9901 | 0.928 | 1.2827 | 0.953 | 1.4904 | 0.899 |
| gjr_t | 0.9955 | 0.932 | 1.2399 | 0.965 | 1.5067 | 0.885 |
| lightgbm_cuantiles | 1.0002 | 0.929 | 1.2568 | 0.942 | 1.5406 | 0.892 |
| sim_hist_pond | 1.0024 | 0.947 | 1.2872 | 0.884 | 1.4642 | 0.914 |

n por grupo: normal = 1332, covid_2020 = 86, estres_2022 = 139

### MXN, h = 21

| modelo | CRPS | CRPS/sim_hist_pond | cob90 | cob95 | cob98 |
|---|---|---|---|---|---|
| gjr_t | 2.0581 | 0.972 | 0.882 | 0.938 | 0.979 |
| ewma_0.94 | 2.0597 | 0.972 | 0.882 | 0.934 | 0.963 |
| bootstrap_est | 2.0609 | 0.973 | 0.895 | 0.940 | 0.979 |
| caminata_aleatoria | 2.0725 | 0.978 | 0.938 | 0.965 | 0.984 |
| bootstrap_est_filtrado | 2.0856 | 0.984 | 0.941 | 0.970 | 0.988 |
| sim_hist_pond | 2.1184 | 1.000 | 0.839 | 0.898 | 0.942 |
| lightgbm_cuantiles | 2.1570 | 1.018 | 0.851 | 0.911 | 0.947 |

Por episodio:

| modelo | CRPS normal | cob95 normal | CRPS covid_2020 | cob95 covid_2020 | CRPS estres_2022 | cob95 estres_2022 |
|---|---|---|---|---|---|---|
| bootstrap_est | 1.8902 | 0.964 | 2.5130 | 0.872 | 3.4172 | 0.755 |
| bootstrap_est_filtrado | 1.9029 | 0.988 | 2.8384 | 0.860 | 3.3705 | 0.863 |
| caminata_aleatoria | 1.9135 | 0.986 | 2.4666 | 0.895 | 3.3517 | 0.806 |
| ewma_0.94 | 1.8683 | 0.955 | 2.8594 | 0.814 | 3.3989 | 0.813 |
| gjr_t | 1.8801 | 0.957 | 2.6705 | 0.837 | 3.3849 | 0.820 |
| lightgbm_cuantiles | 1.9138 | 0.930 | 2.8127 | 0.814 | 4.0813 | 0.784 |
| sim_hist_pond | 1.9647 | 0.917 | 2.8349 | 0.791 | 3.1484 | 0.784 |

n por grupo: normal = 1332, covid_2020 = 86, estres_2022 = 139

### MXN, h = 63

| modelo | CRPS | CRPS/sim_hist_pond | cob90 | cob95 | cob98 |
|---|---|---|---|---|---|
| gjr_t | 3.3510 | 0.908 | 0.897 | 0.961 | 0.988 |
| bootstrap_est | 3.3671 | 0.912 | 0.905 | 0.956 | 0.991 |
| ewma_0.94 | 3.3705 | 0.913 | 0.908 | 0.947 | 0.976 |
| caminata_aleatoria | 3.3887 | 0.918 | 0.950 | 0.979 | 0.991 |
| bootstrap_est_filtrado | 3.4643 | 0.938 | 0.977 | 0.992 | 1.000 |
| sim_hist_pond | 3.6922 | 1.000 | 0.759 | 0.826 | 0.890 |
| lightgbm_cuantiles | 3.7636 | 1.019 | 0.807 | 0.894 | 0.948 |

Por episodio:

| modelo | CRPS normal | cob95 normal | CRPS covid_2020 | cob95 covid_2020 | CRPS estres_2022 | cob95 estres_2022 |
|---|---|---|---|---|---|---|
| bootstrap_est | 3.0919 | 0.974 | 2.9618 | 1.000 | 6.2552 | 0.763 |
| bootstrap_est_filtrado | 3.2024 | 0.994 | 3.5684 | 1.000 | 5.9095 | 0.964 |
| caminata_aleatoria | 3.1347 | 0.989 | 2.9907 | 1.000 | 6.0683 | 0.863 |
| ewma_0.94 | 3.0860 | 0.950 | 3.5260 | 0.988 | 6.0006 | 0.899 |
| gjr_t | 3.0617 | 0.971 | 3.0905 | 1.000 | 6.2852 | 0.842 |
| lightgbm_cuantiles | 3.1899 | 0.920 | 3.5392 | 0.872 | 9.4004 | 0.655 |
| sim_hist_pond | 3.5679 | 0.842 | 3.7365 | 0.744 | 4.8560 | 0.727 |

n por grupo: normal = 1332, covid_2020 = 86, estres_2022 = 139

### MXN: VaR al 95 % y 99 % en ambas colas, h = 1 (Kupiec y Christoffersen)

Cola inf = caída de la divisa frente al peso; sup = alza.

| modelo | cola | tasa | p_uc | p_ind | p_cc |
|---|---|---|---|---|---|
| bootstrap_est | inf 1 % | 0.0077 | 0.343 | 0.666 | 0.582 |
| bootstrap_est | inf 5 % | 0.0726 | <0,001 | 0.177 | <0,001 |
| bootstrap_est | sup 5 % | 0.0706 | <0,001 | <0,001 | <0,001 |
| bootstrap_est | sup 1 % | 0.0154 | 0.047 | 0.383 | 0.095 |
| bootstrap_est_filtrado | inf 1 % | 0.0083 | 0.500 | 0.640 | 0.714 |
| bootstrap_est_filtrado | inf 5 % | 0.0527 | 0.632 | 0.208 | 0.403 |
| bootstrap_est_filtrado | sup 5 % | 0.0539 | 0.480 | 0.253 | 0.405 |
| bootstrap_est_filtrado | sup 1 % | 0.0116 | 0.546 | 0.516 | 0.675 |
| caminata_aleatoria | inf 1 % | 0.0090 | 0.684 | 0.614 | 0.811 |
| caminata_aleatoria | inf 5 % | 0.0218 | <0,001 | 0.218 | <0,001 |
| caminata_aleatoria | sup 5 % | 0.0334 | 0.001 | 0.366 | 0.004 |
| caminata_aleatoria | sup 1 % | 0.0116 | 0.546 | 0.202 | 0.369 |
| ewma_0.94 | inf 1 % | 0.0141 | 0.123 | 0.427 | 0.222 |
| ewma_0.94 | inf 5 % | 0.0533 | 0.553 | 0.230 | 0.408 |
| ewma_0.94 | sup 5 % | 0.0539 | 0.480 | 0.253 | 0.405 |
| ewma_0.94 | sup 1 % | 0.0167 | 0.015 | 0.347 | 0.034 |
| gjr_t | inf 1 % | 0.0116 | 0.546 | 0.516 | 0.675 |
| gjr_t | inf 5 % | 0.0591 | 0.109 | 0.839 | 0.272 |
| gjr_t | sup 5 % | 0.0604 | 0.069 | 0.567 | 0.162 |
| gjr_t | sup 1 % | 0.0128 | 0.280 | 0.470 | 0.430 |
| lightgbm_cuantiles | inf 1 % | 0.0109 | 0.720 | 0.540 | 0.777 |
| lightgbm_cuantiles | inf 5 % | 0.0662 | 0.005 | 0.022 | 0.001 |
| lightgbm_cuantiles | sup 5 % | 0.0591 | 0.109 | 0.839 | 0.272 |
| lightgbm_cuantiles | sup 1 % | 0.0154 | 0.047 | 0.386 | 0.095 |
| sim_hist_pond | inf 1 % | 0.0096 | 0.884 | 0.589 | 0.855 |
| sim_hist_pond | inf 5 % | 0.0578 | 0.168 | 0.105 | 0.104 |
| sim_hist_pond | sup 5 % | 0.0539 | 0.480 | 0.006 | 0.017 |
| sim_hist_pond | sup 1 % | 0.0122 | 0.398 | 0.229 | 0.339 |

### Model Confidence Set (α = 0,10)

Conjunto de modelos que, con 90 % de confianza, contiene al de menor CRPS esperado (Hansen, Lunde y Nason). Compara TODOS los modelos a la vez, líneas base incluidas, así que no premia al ganador de muchas pruebas por pares. Bootstrap estacionario, 5000 réplicas, bloque máx(2h, 10), estadístico de rango, semilla fija. p_mcs ≥ 0,10 ⇒ el modelo queda en el conjunto.

### h = 1

| modelo | CRPS | p_mcs | en el MCS |
|---|---|---|---|
| lightgbm_cuantiles | 0.4464 | 1.000 | **sí** |
| gjr_t | 0.4469 | 0.867 | **sí** |
| ewma_0.94 | 0.4472 | 0.867 | **sí** |
| bootstrap_est_filtrado | 0.4473 | 0.867 | **sí** |
| sim_hist_pond | 0.4494 | 0.621 | **sí** |
| bootstrap_est | 0.4532 | 0.056 | no |
| caminata_aleatoria | 0.4540 | 0.022 | no |

Conjunto superior en h=1 (5 de 7, n = 1557, bloque 10): `lightgbm_cuantiles`, `gjr_t`, `ewma_0.94`, `bootstrap_est_filtrado`, `sim_hist_pond`.

### h = 5

| modelo | CRPS | p_mcs | en el MCS |
|---|---|---|---|
| bootstrap_est_filtrado | 1.0509 | 1.000 | **sí** |
| ewma_0.94 | 1.0509 | 0.986 | **sí** |
| gjr_t | 1.0546 | 0.655 | **sí** |
| caminata_aleatoria | 1.0555 | 0.698 | **sí** |
| sim_hist_pond | 1.0594 | 0.656 | **sí** |
| bootstrap_est | 1.0601 | 0.545 | **sí** |
| lightgbm_cuantiles | 1.0626 | 0.451 | **sí** |

Conjunto superior en h=5 (7 de 7, n = 1557, bloque 10): `bootstrap_est_filtrado`, `ewma_0.94`, `gjr_t`, `caminata_aleatoria`, `sim_hist_pond`, `bootstrap_est`, `lightgbm_cuantiles`.

### h = 21

| modelo | CRPS | p_mcs | en el MCS |
|---|---|---|---|
| gjr_t | 2.0581 | 1.000 | **sí** |
| ewma_0.94 | 2.0597 | 0.968 | **sí** |
| bootstrap_est | 2.0609 | 0.968 | **sí** |
| caminata_aleatoria | 2.0725 | 0.876 | **sí** |
| bootstrap_est_filtrado | 2.0856 | 0.398 | **sí** |
| sim_hist_pond | 2.1184 | 0.563 | **sí** |
| lightgbm_cuantiles | 2.1570 | 0.286 | **sí** |

Conjunto superior en h=21 (7 de 7, n = 1557, bloque 42): `gjr_t`, `ewma_0.94`, `bootstrap_est`, `caminata_aleatoria`, `bootstrap_est_filtrado`, `sim_hist_pond`, `lightgbm_cuantiles`.

### h = 63

| modelo | CRPS | p_mcs | en el MCS |
|---|---|---|---|
| gjr_t | 3.3510 | 1.000 | **sí** |
| bootstrap_est | 3.3671 | 0.742 | **sí** |
| ewma_0.94 | 3.3705 | 0.800 | **sí** |
| caminata_aleatoria | 3.3887 | 0.800 | **sí** |
| bootstrap_est_filtrado | 3.4643 | 0.245 | **sí** |
| sim_hist_pond | 3.6922 | 0.515 | **sí** |
| lightgbm_cuantiles | 3.7636 | 0.493 | **sí** |

Conjunto superior en h=63 (7 de 7, n = 1557, bloque 126): `gjr_t`, `bootstrap_est`, `ewma_0.94`, `caminata_aleatoria`, `bootstrap_est_filtrado`, `sim_hist_pond`, `lightgbm_cuantiles`.

### Semáforo de Basilea (VaR al 99 %, h = 1)

Excepciones en ventanas móviles de 250 observaciones: verde 0-4, amarillo 5-9, rojo 10 o más (esperadas 2,5). Porcentaje de ventanas en cada zona. Cola inferior = caída del dólar; superior = alza.

| modelo | cola | verde | amarillo | rojo | máx. excepciones | media por ventana |
|---|---|---|---|---|---|---|
| bootstrap_est | inferior | 95.9 % | 4.1 % | 0.0 % | 6 | 1.40 |
| bootstrap_est | superior | 70.3 % | 21.6 % | 8.1 % | 11 | 3.61 |
| bootstrap_est_filtrado | inferior | 100.0 % | 0.0 % | 0.0 % | 4 | 1.94 |
| bootstrap_est_filtrado | superior | 87.4 % | 12.6 % | 0.0 % | 6 | 2.93 |
| caminata_aleatoria | inferior | 95.9 % | 4.1 % | 0.0 % | 6 | 1.78 |
| caminata_aleatoria | superior | 85.9 % | 14.1 % | 0.0 % | 7 | 2.65 |
| ewma_0.94 | inferior | 76.9 % | 23.1 % | 0.0 % | 6 | 3.53 |
| ewma_0.94 | superior | 63.8 % | 36.2 % | 0.0 % | 7 | 4.23 |
| gjr_t | inferior | 88.6 % | 11.4 % | 0.0 % | 5 | 2.80 |
| gjr_t | superior | 76.4 % | 23.6 % | 0.0 % | 7 | 3.13 |
| lightgbm_cuantiles | inferior | 97.3 % | 2.7 % | 0.0 % | 6 | 2.69 |
| lightgbm_cuantiles | superior | 68.3 % | 31.7 % | 0.0 % | 6 | 3.85 |
| sim_hist_pond | inferior | 99.5 % | 0.5 % | 0.0 % | 5 | 2.21 |
| sim_hist_pond | superior | 90.3 % | 9.7 % | 0.0 % | 6 | 2.58 |

### Expected Shortfall al 97,5 % y prueba Z2 de Acerbi-Székely (h = 1)

ES = promedio de la cola de probabilidad 2,5 % de cada pronóstico (rejilla de 25 cuantiles pedida en la misma corrida). Z2 = 1 − Σ y·I/(T·α·ES): vale 0 si VaR y ES son correctos y es negativo si el riesgo de cola está subestimado. «exceso» = promedio de y/ES en los días de violación (1 = el ES acierta la magnitud). Umbral de referencia del artículo: Z2 < −0,70 rechaza al 5 %. No hay p-valor exacto (no se guardan las simulaciones completas).

| modelo | cola | violaciones | esperadas | exceso | Z2 | al 5 % |
|---|---|---|---|---|---|---|
| bootstrap_est | inferior | 36 | 38.9 | 0.872 | 0.193 | no rechaza |
| bootstrap_est | superior | 53 | 38.9 | 0.916 | -0.248 | no rechaza |
| bootstrap_est_filtrado | inferior | 33 | 38.9 | 1.023 | 0.133 | no rechaza |
| bootstrap_est_filtrado | superior | 39 | 38.9 | 1.009 | -0.011 | no rechaza |
| caminata_aleatoria | inferior | 19 | 38.9 | 1.328 | 0.352 | no rechaza |
| caminata_aleatoria | superior | 36 | 38.9 | 1.057 | 0.022 | no rechaza |
| ewma_0.94 | inferior | 46 | 38.9 | 1.149 | -0.358 | no rechaza |
| ewma_0.94 | superior | 45 | 38.9 | 1.112 | -0.286 | no rechaza |
| gjr_t | inferior | 45 | 38.9 | 1.026 | -0.186 | no rechaza |
| gjr_t | superior | 44 | 38.9 | 0.995 | -0.125 | no rechaza |
| sim_hist_pond | inferior | 45 | 38.9 | 1.009 | -0.167 | no rechaza |
| sim_hist_pond | superior | 40 | 38.9 | 1.057 | -0.086 | no rechaza |

ES «no aplica»:
- `lightgbm_cuantiles`: no aplica: entrena un modelo por nivel solo para los 11 niveles del protocolo; un cuantil del 0,25 % se apoyaría en muy pocas observaciones por nivel.

### Uniformidad del PIT

Ji-cuadrado sobre las 12 casillas que definen los 11 cuantiles (si el pronóstico está calibrado, cada casilla recibe su probabilidad nominal). A h = 1 es exacta; a h > 1 las observaciones se traslapan: se usa n efectivo = n/h, se fusionan casillas extremas con menos de 5 esperadas y el p-valor es **aproximado**. p < 0,05 rechaza la calibración.

| modelo | p (h=1) | p (h=5), aprox. | p (h=21), aprox. | p (h=63), aprox. |
|---|---|---|---|---|
| bootstrap_est | <0,001 | 0.031 | 0.992 | 0.975 |
| bootstrap_est_filtrado | 0.457 | 0.992 | 0.569 | 0.608 |
| caminata_aleatoria | <0,001 | 0.523 | 0.658 | 0.817 |
| ewma_0.94 | 0.113 | 0.874 | 0.996 | 0.994 |
| gjr_t | 0.009 | 0.389 | 0.958 | 0.911 |
| lightgbm_cuantiles | 0.009 | 0.425 | 0.916 | 0.422 |
| sim_hist_pond | 0.803 | 0.994 | 0.932 | 0.725 |

![PIT por casillas](figs/prueba_multidivisa_MXN_pit.png)

Figura: frecuencia observada sobre nominal por casilla, para el modelo de menor CRPS en cada horizonte. 1 = calibrado; barras extremas > 1 = colas subcubiertas.

### Acierto direccional (h = 1, diagnóstico)

Signo de la mediana pronosticada contra el signo del rendimiento observado (se descartan los ceros). Binomial: H0 acierto = 50 %. Pesaran-Timmermann (PT): descuenta el acierto que se logra por predecir siempre el signo más frecuente. Se reporta, no se optimiza. En los modelos de media cero que simulan, la mediana es ruido de simulación: su acierto ronda el 50 % por construcción. «no aplica» = mediana siempre cero o de un solo signo.

| modelo | acierto | n | p binomial | PT S | p PT |
|---|---|---|---|---|---|
| bootstrap_est | 50.8 % | 1542 | 0.558 | 0.74 | 0.231 |
| bootstrap_est_filtrado | 50.8 % | 1542 | 0.558 | 0.74 | 0.231 |
| caminata_aleatoria | no aplica | 0 | — | — | — |
| ewma_0.94 | no aplica | 0 | — | — | — |
| gjr_t | 50.4 % | 1557 | 0.761 | 0.33 | 0.371 |
| lightgbm_cuantiles | 51.8 % | 1557 | 0.171 | 1.37 | 0.085 |
| sim_hist_pond | 52.7 % | 1557 | 0.038 | 2.15 | 0.016 |

### Horizontes largos (h = 126 y 252): cobertura con n efectivo

Corrida aparte (runs/backtest_largo/). Los orígenes diarios se traslapan casi por completo: la evidencia equivale a n/h ventanas independientes. Se reporta la cobertura observada y el intervalo binomial exacto del 95 % con n efectivo. Es **descriptivo**: «compatible» solo dice que el nominal cae en un intervalo muy ancho. Sin MCS ni Diebold-Mariano a estos horizontes (N1).

| modelo | h | intervalo | cobertura | n | n efectivo | IC 95 % (n ef.) | compatible | CRPS (descr.) |
|---|---|---|---|---|---|---|---|---|
| bootstrap_est | 126 | 90 % | 0.909 | 1368 | 11 | 0.59 – 1.00 | sí | 4.601 |
| bootstrap_est | 126 | 95 % | 0.931 | 1368 | 11 | 0.59 – 1.00 | sí | 4.601 |
| bootstrap_est | 252 | 90 % | 0.879 | 1368 | 5 | 0.28 – 0.99 | sí | 7.586 |
| bootstrap_est | 252 | 95 % | 0.910 | 1368 | 5 | 0.48 – 1.00 | sí | 7.586 |
| bootstrap_est_filtrado | 126 | 90 % | 0.969 | 1368 | 11 | 0.72 – 1.00 | sí | 4.866 |
| bootstrap_est_filtrado | 126 | 95 % | 0.990 | 1368 | 11 | 0.72 – 1.00 | sí | 4.866 |
| bootstrap_est_filtrado | 252 | 90 % | 0.950 | 1368 | 5 | 0.48 – 1.00 | sí | 7.862 |
| bootstrap_est_filtrado | 252 | 95 % | 0.996 | 1368 | 5 | 0.48 – 1.00 | sí | 7.862 |
| caminata_aleatoria | 126 | 90 % | 0.931 | 1368 | 11 | 0.59 – 1.00 | sí | 4.658 |
| caminata_aleatoria | 126 | 95 % | 0.960 | 1368 | 11 | 0.72 – 1.00 | sí | 4.658 |
| caminata_aleatoria | 252 | 90 % | 0.911 | 1368 | 5 | 0.48 – 1.00 | sí | 7.392 |
| caminata_aleatoria | 252 | 95 % | 0.958 | 1368 | 5 | 0.48 – 1.00 | sí | 7.392 |
| ewma_0.94 | 126 | 90 % | 0.920 | 1368 | 11 | 0.59 – 1.00 | sí | 4.500 |
| ewma_0.94 | 126 | 95 % | 0.964 | 1368 | 11 | 0.72 – 1.00 | sí | 4.500 |
| ewma_0.94 | 252 | 90 % | 0.846 | 1368 | 5 | 0.28 – 0.99 | sí | 7.576 |
| ewma_0.94 | 252 | 95 % | 0.892 | 1368 | 5 | 0.28 – 0.99 | sí | 7.576 |
| gjr_t | 126 | 90 % | 0.906 | 1368 | 11 | 0.59 – 1.00 | sí | 4.505 |
| gjr_t | 126 | 95 % | 0.943 | 1368 | 11 | 0.59 – 1.00 | sí | 4.505 |
| gjr_t | 252 | 90 % | 0.868 | 1368 | 5 | 0.28 – 0.99 | sí | 7.395 |
| gjr_t | 252 | 95 % | 0.911 | 1368 | 5 | 0.48 – 1.00 | sí | 7.395 |
| sim_hist_pond | 126 | 90 % | 0.761 | 1368 | 11 | 0.39 – 0.94 | sí | 5.380 |
| sim_hist_pond | 126 | 95 % | 0.808 | 1368 | 11 | 0.48 – 0.98 | sí | 5.380 |
| sim_hist_pond | 252 | 90 % | 0.537 | 1368 | 5 | 0.15 – 0.95 | sí | 9.634 |
| sim_hist_pond | 252 | 95 % | 0.572 | 1368 | 5 | 0.15 – 0.95 | **no** | 9.634 |

## JPY/COP (descriptivo)

### JPY, h = 1

| modelo | CRPS | CRPS/sim_hist_pond | cob90 | cob95 | cob98 |
|---|---|---|---|---|---|
| lightgbm_cuantiles | 0.5226 | 0.988 | 0.891 | 0.945 | 0.972 |
| bootstrap_est_filtrado | 0.5252 | 0.993 | 0.902 | 0.952 | 0.981 |
| gjr_t | 0.5252 | 0.992 | 0.886 | 0.942 | 0.979 |
| ewma_0.94 | 0.5261 | 0.994 | 0.897 | 0.938 | 0.968 |
| sim_hist_pond | 0.5292 | 1.000 | 0.897 | 0.947 | 0.972 |
| bootstrap_est | 0.5310 | 1.003 | 0.881 | 0.940 | 0.978 |
| caminata_aleatoria | 0.5312 | 1.004 | 0.896 | 0.932 | 0.961 |

Por episodio:

| modelo | CRPS normal | cob95 normal | CRPS covid_2020 | cob95 covid_2020 | CRPS estres_2022 | cob95 estres_2022 |
|---|---|---|---|---|---|---|
| bootstrap_est | 0.4850 | 0.955 | 0.9306 | 0.802 | 0.7244 | 0.878 |
| bootstrap_est_filtrado | 0.4840 | 0.951 | 0.8941 | 0.919 | 0.6917 | 0.978 |
| caminata_aleatoria | 0.4878 | 0.951 | 0.9166 | 0.767 | 0.7092 | 0.849 |
| ewma_0.94 | 0.4848 | 0.936 | 0.9000 | 0.907 | 0.6909 | 0.978 |
| gjr_t | 0.4838 | 0.941 | 0.8906 | 0.919 | 0.6965 | 0.964 |
| lightgbm_cuantiles | 0.4823 | 0.942 | 0.8857 | 0.930 | 0.6838 | 0.986 |
| sim_hist_pond | 0.4840 | 0.959 | 0.9294 | 0.826 | 0.7143 | 0.906 |

n por grupo: normal = 1332, covid_2020 = 86, estres_2022 = 139

### JPY, h = 5

| modelo | CRPS | CRPS/sim_hist_pond | cob90 | cob95 | cob98 |
|---|---|---|---|---|---|
| gjr_t | 1.2792 | 0.996 | 0.865 | 0.921 | 0.962 |
| ewma_0.94 | 1.2800 | 0.997 | 0.869 | 0.923 | 0.954 |
| caminata_aleatoria | 1.2805 | 0.997 | 0.875 | 0.931 | 0.965 |
| bootstrap_est_filtrado | 1.2814 | 0.998 | 0.890 | 0.944 | 0.971 |
| sim_hist_pond | 1.2844 | 1.000 | 0.891 | 0.941 | 0.965 |
| lightgbm_cuantiles | 1.2878 | 1.003 | 0.863 | 0.920 | 0.959 |
| bootstrap_est | 1.2887 | 1.003 | 0.864 | 0.938 | 0.976 |

Por episodio:

| modelo | CRPS normal | cob95 normal | CRPS covid_2020 | cob95 covid_2020 | CRPS estres_2022 | cob95 estres_2022 |
|---|---|---|---|---|---|---|
| bootstrap_est | 1.1924 | 0.953 | 2.4540 | 0.779 | 1.4897 | 0.899 |
| bootstrap_est_filtrado | 1.1915 | 0.944 | 2.3827 | 0.895 | 1.4623 | 0.978 |
| caminata_aleatoria | 1.1844 | 0.947 | 2.4194 | 0.767 | 1.4969 | 0.878 |
| ewma_0.94 | 1.1878 | 0.923 | 2.3864 | 0.872 | 1.4793 | 0.950 |
| gjr_t | 1.1867 | 0.925 | 2.3879 | 0.826 | 1.4791 | 0.942 |
| lightgbm_cuantiles | 1.2049 | 0.918 | 2.3295 | 0.872 | 1.4379 | 0.971 |
| sim_hist_pond | 1.1855 | 0.952 | 2.4313 | 0.791 | 1.5224 | 0.928 |

n por grupo: normal = 1332, covid_2020 = 86, estres_2022 = 139

### JPY, h = 21

| modelo | CRPS | CRPS/sim_hist_pond | cob90 | cob95 | cob98 |
|---|---|---|---|---|---|
| caminata_aleatoria | 2.6251 | 0.975 | 0.870 | 0.916 | 0.957 |
| gjr_t | 2.6400 | 0.981 | 0.853 | 0.913 | 0.951 |
| ewma_0.94 | 2.6550 | 0.986 | 0.851 | 0.909 | 0.950 |
| bootstrap_est | 2.6603 | 0.988 | 0.868 | 0.916 | 0.958 |
| sim_hist_pond | 2.6925 | 1.000 | 0.853 | 0.899 | 0.931 |
| bootstrap_est_filtrado | 2.6958 | 1.001 | 0.891 | 0.938 | 0.964 |
| lightgbm_cuantiles | 2.8196 | 1.047 | 0.824 | 0.879 | 0.932 |

Por episodio:

| modelo | CRPS normal | cob95 normal | CRPS covid_2020 | cob95 covid_2020 | CRPS estres_2022 | cob95 estres_2022 |
|---|---|---|---|---|---|---|
| bootstrap_est | 2.5270 | 0.923 | 4.0108 | 0.744 | 3.1028 | 0.950 |
| bootstrap_est_filtrado | 2.5480 | 0.940 | 4.3870 | 0.860 | 3.0660 | 0.964 |
| caminata_aleatoria | 2.4773 | 0.929 | 3.9788 | 0.791 | 3.2035 | 0.871 |
| ewma_0.94 | 2.4899 | 0.911 | 4.3158 | 0.860 | 3.2095 | 0.928 |
| gjr_t | 2.4766 | 0.917 | 4.1989 | 0.849 | 3.2408 | 0.914 |
| lightgbm_cuantiles | 2.7510 | 0.874 | 3.7775 | 0.826 | 2.8841 | 0.957 |
| sim_hist_pond | 2.5053 | 0.912 | 4.3124 | 0.709 | 3.4835 | 0.885 |

n por grupo: normal = 1332, covid_2020 = 86, estres_2022 = 139

### JPY, h = 63

| modelo | CRPS | CRPS/sim_hist_pond | cob90 | cob95 | cob98 |
|---|---|---|---|---|---|
| caminata_aleatoria | 4.5415 | 0.897 | 0.859 | 0.913 | 0.965 |
| gjr_t | 4.5922 | 0.907 | 0.817 | 0.873 | 0.944 |
| ewma_0.94 | 4.6823 | 0.925 | 0.818 | 0.872 | 0.925 |
| bootstrap_est | 4.7543 | 0.939 | 0.850 | 0.923 | 0.961 |
| bootstrap_est_filtrado | 4.8957 | 0.967 | 0.859 | 0.916 | 0.966 |
| sim_hist_pond | 5.0628 | 1.000 | 0.737 | 0.815 | 0.877 |
| lightgbm_cuantiles | 5.2304 | 1.033 | 0.755 | 0.814 | 0.878 |

Por episodio:

| modelo | CRPS normal | cob95 normal | CRPS covid_2020 | cob95 covid_2020 | CRPS estres_2022 | cob95 estres_2022 |
|---|---|---|---|---|---|---|
| bootstrap_est | 4.8726 | 0.910 | 3.6839 | 1.000 | 4.2836 | 1.000 |
| bootstrap_est_filtrado | 4.9878 | 0.902 | 4.4372 | 1.000 | 4.2971 | 0.993 |
| caminata_aleatoria | 4.5959 | 0.908 | 3.4276 | 1.000 | 4.7091 | 0.914 |
| ewma_0.94 | 4.6796 | 0.861 | 4.2486 | 0.965 | 4.9765 | 0.921 |
| gjr_t | 4.6153 | 0.861 | 3.6254 | 0.988 | 4.9694 | 0.921 |
| lightgbm_cuantiles | 5.4659 | 0.784 | 3.9571 | 0.977 | 3.7608 | 1.000 |
| sim_hist_pond | 5.0321 | 0.824 | 4.5545 | 0.791 | 5.6714 | 0.741 |

n por grupo: normal = 1332, covid_2020 = 86, estres_2022 = 139

### JPY: VaR al 95 % y 99 % en ambas colas, h = 1 (Kupiec y Christoffersen)

Cola inf = caída de la divisa frente al peso; sup = alza.

| modelo | cola | tasa | p_uc | p_ind | p_cc |
|---|---|---|---|---|---|
| bootstrap_est | inf 1 % | 0.0109 | 0.720 | 0.540 | 0.777 |
| bootstrap_est | inf 5 % | 0.0642 | 0.013 | 0.159 | 0.017 |
| bootstrap_est | sup 5 % | 0.0552 | 0.351 | <0,001 | <0,001 |
| bootstrap_est | sup 1 % | 0.0109 | 0.720 | 0.012 | 0.040 |
| bootstrap_est_filtrado | inf 1 % | 0.0090 | 0.684 | 0.113 | 0.263 |
| bootstrap_est_filtrado | inf 5 % | 0.0462 | 0.491 | 0.847 | 0.774 |
| bootstrap_est_filtrado | sup 5 % | 0.0514 | 0.803 | 0.168 | 0.375 |
| bootstrap_est_filtrado | sup 1 % | 0.0103 | 0.913 | 0.564 | 0.842 |
| caminata_aleatoria | inf 1 % | 0.0135 | 0.189 | 0.286 | 0.239 |
| caminata_aleatoria | inf 5 % | 0.0495 | 0.921 | 0.015 | 0.053 |
| caminata_aleatoria | sup 5 % | 0.0546 | 0.412 | <0,001 | 0.002 |
| caminata_aleatoria | sup 1 % | 0.0257 | <0,001 | 0.020 | <0,001 |
| ewma_0.94 | inf 1 % | 0.0103 | 0.913 | 0.154 | 0.360 |
| ewma_0.94 | inf 5 % | 0.0424 | 0.158 | 0.901 | 0.366 |
| ewma_0.94 | sup 5 % | 0.0604 | 0.069 | 0.077 | 0.040 |
| ewma_0.94 | sup 1 % | 0.0218 | <0,001 | <0,001 | <0,001 |
| gjr_t | inf 1 % | 0.0071 | 0.219 | 0.692 | 0.435 |
| gjr_t | inf 5 % | 0.0507 | 0.894 | 0.995 | 0.991 |
| gjr_t | sup 5 % | 0.0636 | 0.018 | 0.028 | 0.006 |
| gjr_t | sup 1 % | 0.0141 | 0.123 | 0.317 | 0.185 |
| lightgbm_cuantiles | inf 1 % | 0.0135 | 0.189 | 0.286 | 0.239 |
| lightgbm_cuantiles | inf 5 % | 0.0539 | 0.480 | 0.787 | 0.751 |
| lightgbm_cuantiles | sup 5 % | 0.0546 | 0.412 | 0.278 | 0.397 |
| lightgbm_cuantiles | sup 1 % | 0.0141 | 0.123 | 0.317 | 0.185 |
| sim_hist_pond | inf 1 % | 0.0116 | 0.546 | 0.516 | 0.675 |
| sim_hist_pond | inf 5 % | 0.0552 | 0.351 | 0.559 | 0.546 |
| sim_hist_pond | sup 5 % | 0.0482 | 0.739 | 0.011 | 0.037 |
| sim_hist_pond | sup 1 % | 0.0161 | 0.027 | 0.006 | 0.002 |

### Model Confidence Set (α = 0,10)

Conjunto de modelos que, con 90 % de confianza, contiene al de menor CRPS esperado (Hansen, Lunde y Nason). Compara TODOS los modelos a la vez, líneas base incluidas, así que no premia al ganador de muchas pruebas por pares. Bootstrap estacionario, 5000 réplicas, bloque máx(2h, 10), estadístico de rango, semilla fija. p_mcs ≥ 0,10 ⇒ el modelo queda en el conjunto.

### h = 1

| modelo | CRPS | p_mcs | en el MCS |
|---|---|---|---|
| lightgbm_cuantiles | 0.5226 | 1.000 | **sí** |
| gjr_t | 0.5252 | 0.149 | **sí** |
| bootstrap_est_filtrado | 0.5252 | 0.149 | **sí** |
| ewma_0.94 | 0.5261 | 0.089 | no |
| sim_hist_pond | 0.5292 | 0.117 | **sí** |
| bootstrap_est | 0.5310 | 0.072 | no |
| caminata_aleatoria | 0.5312 | 0.020 | no |

Conjunto superior en h=1 (4 de 7, n = 1557, bloque 10): `lightgbm_cuantiles`, `gjr_t`, `bootstrap_est_filtrado`, `sim_hist_pond`.

### h = 5

| modelo | CRPS | p_mcs | en el MCS |
|---|---|---|---|
| gjr_t | 1.2792 | 1.000 | **sí** |
| ewma_0.94 | 1.2800 | 0.975 | **sí** |
| caminata_aleatoria | 1.2805 | 0.975 | **sí** |
| bootstrap_est_filtrado | 1.2814 | 0.975 | **sí** |
| sim_hist_pond | 1.2844 | 0.975 | **sí** |
| lightgbm_cuantiles | 1.2878 | 0.927 | **sí** |
| bootstrap_est | 1.2887 | 0.087 | no |

Conjunto superior en h=5 (6 de 7, n = 1557, bloque 10): `gjr_t`, `ewma_0.94`, `caminata_aleatoria`, `bootstrap_est_filtrado`, `sim_hist_pond`, `lightgbm_cuantiles`.

### h = 21

| modelo | CRPS | p_mcs | en el MCS |
|---|---|---|---|
| caminata_aleatoria | 2.6251 | 1.000 | **sí** |
| gjr_t | 2.6400 | 0.421 | **sí** |
| ewma_0.94 | 2.6550 | 0.340 | **sí** |
| bootstrap_est | 2.6603 | 0.287 | **sí** |
| sim_hist_pond | 2.6925 | 0.350 | **sí** |
| bootstrap_est_filtrado | 2.6958 | 0.146 | **sí** |
| lightgbm_cuantiles | 2.8196 | 0.151 | **sí** |

Conjunto superior en h=21 (7 de 7, n = 1557, bloque 42): `caminata_aleatoria`, `gjr_t`, `ewma_0.94`, `bootstrap_est`, `sim_hist_pond`, `bootstrap_est_filtrado`, `lightgbm_cuantiles`.

### h = 63

| modelo | CRPS | p_mcs | en el MCS |
|---|---|---|---|
| caminata_aleatoria | 4.5415 | 1.000 | **sí** |
| gjr_t | 4.5922 | 0.245 | **sí** |
| ewma_0.94 | 4.6823 | 0.172 | **sí** |
| bootstrap_est | 4.7543 | 0.071 | no |
| bootstrap_est_filtrado | 4.8957 | 0.007 | no |
| sim_hist_pond | 5.0628 | 0.172 | **sí** |
| lightgbm_cuantiles | 5.2304 | 0.172 | **sí** |

Conjunto superior en h=63 (5 de 7, n = 1557, bloque 126): `caminata_aleatoria`, `gjr_t`, `ewma_0.94`, `sim_hist_pond`, `lightgbm_cuantiles`.

### Semáforo de Basilea (VaR al 99 %, h = 1)

Excepciones en ventanas móviles de 250 observaciones: verde 0-4, amarillo 5-9, rojo 10 o más (esperadas 2,5). Porcentaje de ventanas en cada zona. Cola inferior = caída del dólar; superior = alza.

| modelo | cola | verde | amarillo | rojo | máx. excepciones | media por ventana |
|---|---|---|---|---|---|---|
| bootstrap_est | inferior | 83.1 % | 16.9 % | 0.0 % | 6 | 2.41 |
| bootstrap_est | superior | 94.1 % | 5.9 % | 0.0 % | 5 | 2.18 |
| bootstrap_est_filtrado | inferior | 90.9 % | 9.1 % | 0.0 % | 5 | 2.12 |
| bootstrap_est_filtrado | superior | 97.7 % | 2.3 % | 0.0 % | 5 | 2.48 |
| caminata_aleatoria | inferior | 75.8 % | 24.2 % | 0.0 % | 8 | 3.13 |
| caminata_aleatoria | superior | 39.3 % | 44.3 % | 16.4 % | 12 | 5.96 |
| ewma_0.94 | inferior | 90.9 % | 9.1 % | 0.0 % | 5 | 2.39 |
| ewma_0.94 | superior | 40.6 % | 54.4 % | 5.0 % | 11 | 5.05 |
| gjr_t | inferior | 100.0 % | 0.0 % | 0.0 % | 4 | 1.61 |
| gjr_t | superior | 78.6 % | 21.4 % | 0.0 % | 6 | 3.30 |
| lightgbm_cuantiles | inferior | 76.1 % | 23.9 % | 0.0 % | 7 | 3.20 |
| lightgbm_cuantiles | superior | 79.2 % | 20.8 % | 0.0 % | 8 | 3.24 |
| sim_hist_pond | inferior | 91.7 % | 8.3 % | 0.0 % | 5 | 2.49 |
| sim_hist_pond | superior | 74.9 % | 25.1 % | 0.0 % | 7 | 3.18 |

### Expected Shortfall al 97,5 % y prueba Z2 de Acerbi-Székely (h = 1)

ES = promedio de la cola de probabilidad 2,5 % de cada pronóstico (rejilla de 25 cuantiles pedida en la misma corrida). Z2 = 1 − Σ y·I/(T·α·ES): vale 0 si VaR y ES son correctos y es negativo si el riesgo de cola está subestimado. «exceso» = promedio de y/ES en los días de violación (1 = el ES acierta la magnitud). Umbral de referencia del artículo: Z2 < −0,70 rechaza al 5 %. No hay p-valor exacto (no se guardan las simulaciones completas).

| modelo | cola | violaciones | esperadas | exceso | Z2 | al 5 % |
|---|---|---|---|---|---|---|
| bootstrap_est | inferior | 51 | 38.9 | 0.966 | -0.266 | no rechaza |
| bootstrap_est | superior | 43 | 38.9 | 1.036 | -0.144 | no rechaza |
| bootstrap_est_filtrado | inferior | 36 | 38.9 | 1.093 | -0.011 | no rechaza |
| bootstrap_est_filtrado | superior | 39 | 38.9 | 1.006 | -0.008 | no rechaza |
| caminata_aleatoria | inferior | 45 | 38.9 | 1.087 | -0.256 | no rechaza |
| caminata_aleatoria | superior | 61 | 38.9 | 1.194 | -0.871 | **rechaza** |
| ewma_0.94 | inferior | 40 | 38.9 | 1.142 | -0.174 | no rechaza |
| ewma_0.94 | superior | 56 | 38.9 | 1.168 | -0.680 | no rechaza |
| gjr_t | inferior | 33 | 38.9 | 1.069 | 0.094 | no rechaza |
| gjr_t | superior | 58 | 38.9 | 1.026 | -0.529 | no rechaza |
| sim_hist_pond | inferior | 45 | 38.9 | 1.033 | -0.195 | no rechaza |
| sim_hist_pond | superior | 38 | 38.9 | 1.120 | -0.093 | no rechaza |

ES «no aplica»:
- `lightgbm_cuantiles`: no aplica: entrena un modelo por nivel solo para los 11 niveles del protocolo; un cuantil del 0,25 % se apoyaría en muy pocas observaciones por nivel.

### Uniformidad del PIT

Ji-cuadrado sobre las 12 casillas que definen los 11 cuantiles (si el pronóstico está calibrado, cada casilla recibe su probabilidad nominal). A h = 1 es exacta; a h > 1 las observaciones se traslapan: se usa n efectivo = n/h, se fusionan casillas extremas con menos de 5 esperadas y el p-valor es **aproximado**. p < 0,05 rechaza la calibración.

| modelo | p (h=1) | p (h=5), aprox. | p (h=21), aprox. | p (h=63), aprox. |
|---|---|---|---|---|
| bootstrap_est | 0.001 | 0.038 | 0.313 | 0.202 |
| bootstrap_est_filtrado | 0.258 | 0.780 | 0.414 | 0.229 |
| caminata_aleatoria | <0,001 | 0.697 | 0.707 | 0.547 |
| ewma_0.94 | <0,001 | 0.343 | 0.651 | 0.634 |
| gjr_t | 0.001 | 0.174 | 0.637 | 0.535 |
| lightgbm_cuantiles | 0.079 | 0.137 | 0.164 | 0.194 |
| sim_hist_pond | 0.373 | 0.998 | 0.889 | 0.807 |

![PIT por casillas](figs/prueba_multidivisa_JPY_pit.png)

Figura: frecuencia observada sobre nominal por casilla, para el modelo de menor CRPS en cada horizonte. 1 = calibrado; barras extremas > 1 = colas subcubiertas.

### Acierto direccional (h = 1, diagnóstico)

Signo de la mediana pronosticada contra el signo del rendimiento observado (se descartan los ceros). Binomial: H0 acierto = 50 %. Pesaran-Timmermann (PT): descuenta el acierto que se logra por predecir siempre el signo más frecuente. Se reporta, no se optimiza. En los modelos de media cero que simulan, la mediana es ruido de simulación: su acierto ronda el 50 % por construcción. «no aplica» = mediana siempre cero o de un solo signo.

| modelo | acierto | n | p binomial | PT S | p PT |
|---|---|---|---|---|---|
| bootstrap_est | 51.4 % | 1557 | 0.265 | 0.13 | 0.447 |
| bootstrap_est_filtrado | 51.5 % | 1557 | 0.244 | 0.19 | 0.424 |
| caminata_aleatoria | no aplica | 0 | — | — | — |
| ewma_0.94 | no aplica | 0 | — | — | — |
| gjr_t | 50.0 % | 1557 | 1.000 | -0.06 | 0.522 |
| lightgbm_cuantiles | 53.0 % | 1557 | 0.020 | 2.16 | 0.015 |
| sim_hist_pond | 52.8 % | 1557 | 0.029 | -0.95 | 0.829 |

### Horizontes largos (h = 126 y 252): cobertura con n efectivo

Corrida aparte (runs/backtest_largo/). Los orígenes diarios se traslapan casi por completo: la evidencia equivale a n/h ventanas independientes. Se reporta la cobertura observada y el intervalo binomial exacto del 95 % con n efectivo. Es **descriptivo**: «compatible» solo dice que el nominal cae en un intervalo muy ancho. Sin MCS ni Diebold-Mariano a estos horizontes (N1).

| modelo | h | intervalo | cobertura | n | n efectivo | IC 95 % (n ef.) | compatible | CRPS (descr.) |
|---|---|---|---|---|---|---|---|---|
| bootstrap_est | 126 | 90 % | 0.827 | 1368 | 11 | 0.48 – 0.98 | sí | 6.802 |
| bootstrap_est | 126 | 95 % | 0.904 | 1368 | 11 | 0.59 – 1.00 | sí | 6.802 |
| bootstrap_est | 252 | 90 % | 0.770 | 1368 | 5 | 0.28 – 0.99 | sí | 10.736 |
| bootstrap_est | 252 | 95 % | 0.825 | 1368 | 5 | 0.28 – 0.99 | sí | 10.736 |
| bootstrap_est_filtrado | 126 | 90 % | 0.873 | 1368 | 11 | 0.59 – 1.00 | sí | 6.984 |
| bootstrap_est_filtrado | 126 | 95 % | 0.944 | 1368 | 11 | 0.59 – 1.00 | sí | 6.984 |
| bootstrap_est_filtrado | 252 | 90 % | 0.825 | 1368 | 5 | 0.28 – 0.99 | sí | 11.123 |
| bootstrap_est_filtrado | 252 | 95 % | 0.873 | 1368 | 5 | 0.28 – 0.99 | sí | 11.123 |
| caminata_aleatoria | 126 | 90 % | 0.882 | 1368 | 11 | 0.59 – 1.00 | sí | 6.179 |
| caminata_aleatoria | 126 | 95 % | 0.942 | 1368 | 11 | 0.59 – 1.00 | sí | 6.179 |
| caminata_aleatoria | 252 | 90 % | 0.849 | 1368 | 5 | 0.28 – 0.99 | sí | 8.573 |
| caminata_aleatoria | 252 | 95 % | 0.906 | 1368 | 5 | 0.48 – 1.00 | sí | 8.573 |
| ewma_0.94 | 126 | 90 % | 0.814 | 1368 | 11 | 0.48 – 0.98 | sí | 6.303 |
| ewma_0.94 | 126 | 95 % | 0.904 | 1368 | 11 | 0.59 – 1.00 | sí | 6.303 |
| ewma_0.94 | 252 | 90 % | 0.862 | 1368 | 5 | 0.28 – 0.99 | sí | 8.724 |
| ewma_0.94 | 252 | 95 % | 0.914 | 1368 | 5 | 0.48 – 1.00 | sí | 8.724 |
| gjr_t | 126 | 90 % | 0.826 | 1368 | 11 | 0.48 – 0.98 | sí | 6.200 |
| gjr_t | 126 | 95 % | 0.925 | 1368 | 11 | 0.59 – 1.00 | sí | 6.200 |
| gjr_t | 252 | 90 % | 0.831 | 1368 | 5 | 0.28 – 0.99 | sí | 8.534 |
| gjr_t | 252 | 95 % | 0.863 | 1368 | 5 | 0.28 – 0.99 | sí | 8.534 |
| sim_hist_pond | 126 | 90 % | 0.616 | 1368 | 11 | 0.31 – 0.89 | **no** | 8.320 |
| sim_hist_pond | 126 | 95 % | 0.767 | 1368 | 11 | 0.39 – 0.94 | **no** | 8.320 |
| sim_hist_pond | 252 | 90 % | 0.586 | 1368 | 5 | 0.15 – 0.95 | sí | 11.173 |
| sim_hist_pond | 252 | 95 % | 0.677 | 1368 | 5 | 0.15 – 0.95 | **no** | 11.173 |

## CNY/COP (descriptivo)

### CNY, h = 1

| modelo | CRPS | CRPS/sim_hist_pond | cob90 | cob95 | cob98 |
|---|---|---|---|---|---|
| lightgbm_cuantiles | 0.4350 | 0.979 | 0.876 | 0.933 | 0.969 |
| ewma_0.94 | 0.4406 | 0.991 | 0.898 | 0.943 | 0.966 |
| bootstrap_est_filtrado | 0.4415 | 0.993 | 0.904 | 0.952 | 0.983 |
| gjr_t | 0.4429 | 0.996 | 0.866 | 0.934 | 0.972 |
| sim_hist_pond | 0.4446 | 1.000 | 0.893 | 0.940 | 0.977 |
| caminata_aleatoria | 0.4460 | 1.003 | 0.891 | 0.938 | 0.964 |
| bootstrap_est | 0.4605 | 1.036 | 0.793 | 0.895 | 0.960 |

Por episodio:

| modelo | CRPS normal | cob95 normal | CRPS covid_2020 | cob95 covid_2020 | CRPS estres_2022 | cob95 estres_2022 |
|---|---|---|---|---|---|---|
| bootstrap_est | 0.4203 | 0.923 | 0.7190 | 0.721 | 0.6858 | 0.727 |
| bootstrap_est_filtrado | 0.4087 | 0.950 | 0.6652 | 0.942 | 0.6176 | 0.978 |
| caminata_aleatoria | 0.4108 | 0.959 | 0.6773 | 0.814 | 0.6402 | 0.813 |
| ewma_0.94 | 0.4071 | 0.943 | 0.6667 | 0.930 | 0.6217 | 0.950 |
| gjr_t | 0.4101 | 0.935 | 0.6557 | 0.919 | 0.6253 | 0.942 |
| lightgbm_cuantiles | 0.4027 | 0.931 | 0.6658 | 0.919 | 0.6015 | 0.957 |
| sim_hist_pond | 0.4080 | 0.952 | 0.6928 | 0.826 | 0.6412 | 0.899 |

n por grupo: normal = 1332, covid_2020 = 86, estres_2022 = 139

### CNY, h = 5

| modelo | CRPS | CRPS/sim_hist_pond | cob90 | cob95 | cob98 |
|---|---|---|---|---|---|
| ewma_0.94 | 1.0783 | 0.993 | 0.864 | 0.911 | 0.954 |
| caminata_aleatoria | 1.0819 | 0.997 | 0.867 | 0.922 | 0.960 |
| sim_hist_pond | 1.0856 | 1.000 | 0.880 | 0.938 | 0.971 |
| lightgbm_cuantiles | 1.0858 | 1.000 | 0.871 | 0.935 | 0.965 |
| bootstrap_est_filtrado | 1.0863 | 1.001 | 0.918 | 0.958 | 0.985 |
| gjr_t | 1.0931 | 1.007 | 0.821 | 0.893 | 0.956 |
| bootstrap_est | 1.1157 | 1.028 | 0.821 | 0.909 | 0.969 |

Por episodio:

| modelo | CRPS normal | cob95 normal | CRPS covid_2020 | cob95 covid_2020 | CRPS estres_2022 | cob95 estres_2022 |
|---|---|---|---|---|---|---|
| bootstrap_est | 1.0001 | 0.932 | 2.0567 | 0.721 | 1.6415 | 0.806 |
| bootstrap_est_filtrado | 0.9911 | 0.960 | 1.9020 | 0.919 | 1.4942 | 0.964 |
| caminata_aleatoria | 0.9739 | 0.942 | 1.9413 | 0.779 | 1.5854 | 0.820 |
| ewma_0.94 | 0.9780 | 0.914 | 1.8982 | 0.872 | 1.5322 | 0.899 |
| gjr_t | 0.9925 | 0.896 | 1.9259 | 0.837 | 1.5420 | 0.906 |
| lightgbm_cuantiles | 0.9896 | 0.935 | 1.8698 | 0.907 | 1.5229 | 0.957 |
| sim_hist_pond | 0.9781 | 0.956 | 1.9748 | 0.779 | 1.5660 | 0.863 |

n por grupo: normal = 1332, covid_2020 = 86, estres_2022 = 139

### CNY, h = 21

| modelo | CRPS | CRPS/sim_hist_pond | cob90 | cob95 | cob98 |
|---|---|---|---|---|---|
| caminata_aleatoria | 2.1620 | 0.965 | 0.887 | 0.919 | 0.949 |
| ewma_0.94 | 2.1822 | 0.974 | 0.866 | 0.913 | 0.946 |
| gjr_t | 2.1941 | 0.979 | 0.829 | 0.902 | 0.964 |
| bootstrap_est | 2.2057 | 0.984 | 0.855 | 0.923 | 0.954 |
| sim_hist_pond | 2.2407 | 1.000 | 0.865 | 0.915 | 0.933 |
| lightgbm_cuantiles | 2.2585 | 1.008 | 0.869 | 0.922 | 0.957 |
| bootstrap_est_filtrado | 2.2746 | 1.015 | 0.929 | 0.953 | 0.977 |

Por episodio:

| modelo | CRPS normal | cob95 normal | CRPS covid_2020 | cob95 covid_2020 | CRPS estres_2022 | cob95 estres_2022 |
|---|---|---|---|---|---|---|
| bootstrap_est | 2.0266 | 0.944 | 3.8140 | 0.721 | 2.9262 | 0.842 |
| bootstrap_est_filtrado | 2.1021 | 0.961 | 4.0383 | 0.849 | 2.8361 | 0.942 |
| caminata_aleatoria | 1.9767 | 0.947 | 3.6735 | 0.733 | 3.0023 | 0.763 |
| ewma_0.94 | 1.9844 | 0.918 | 3.8476 | 0.849 | 3.0476 | 0.899 |
| gjr_t | 2.0097 | 0.908 | 3.8196 | 0.791 | 2.9562 | 0.906 |
| lightgbm_cuantiles | 2.0973 | 0.924 | 3.4196 | 0.849 | 3.0846 | 0.950 |
| sim_hist_pond | 2.0354 | 0.936 | 4.1013 | 0.674 | 3.0572 | 0.856 |

n por grupo: normal = 1332, covid_2020 = 86, estres_2022 = 139

### CNY, h = 63

| modelo | CRPS | CRPS/sim_hist_pond | cob90 | cob95 | cob98 |
|---|---|---|---|---|---|
| caminata_aleatoria | 3.5830 | 0.891 | 0.890 | 0.925 | 0.954 |
| ewma_0.94 | 3.6250 | 0.901 | 0.870 | 0.916 | 0.951 |
| gjr_t | 3.6730 | 0.913 | 0.822 | 0.911 | 0.978 |
| bootstrap_est | 3.7011 | 0.920 | 0.882 | 0.924 | 0.988 |
| bootstrap_est_filtrado | 4.0224 | 1.000 | 0.917 | 0.952 | 0.992 |
| sim_hist_pond | 4.0225 | 1.000 | 0.785 | 0.821 | 0.880 |
| lightgbm_cuantiles | 4.0710 | 1.012 | 0.821 | 0.891 | 0.929 |

Por episodio:

| modelo | CRPS normal | cob95 normal | CRPS covid_2020 | cob95 covid_2020 | CRPS estres_2022 | cob95 estres_2022 |
|---|---|---|---|---|---|---|
| bootstrap_est | 3.7710 | 0.913 | 3.8204 | 0.965 | 2.9578 | 1.000 |
| bootstrap_est_filtrado | 4.1179 | 0.944 | 4.3543 | 1.000 | 2.9011 | 1.000 |
| caminata_aleatoria | 3.5971 | 0.917 | 3.4829 | 1.000 | 3.5092 | 0.964 |
| ewma_0.94 | 3.6196 | 0.902 | 3.6034 | 1.000 | 3.6899 | 1.000 |
| gjr_t | 3.6823 | 0.897 | 3.5824 | 1.000 | 3.6390 | 0.993 |
| lightgbm_cuantiles | 3.9822 | 0.873 | 4.6457 | 1.000 | 4.5662 | 1.000 |
| sim_hist_pond | 4.1141 | 0.827 | 4.3313 | 0.581 | 2.9536 | 0.914 |

n por grupo: normal = 1332, covid_2020 = 86, estres_2022 = 139

### CNY: VaR al 95 % y 99 % en ambas colas, h = 1 (Kupiec y Christoffersen)

Cola inf = caída de la divisa frente al peso; sup = alza.

| modelo | cola | tasa | p_uc | p_ind | p_cc |
|---|---|---|---|---|---|
| bootstrap_est | inf 1 % | 0.0180 | 0.004 | 0.311 | 0.010 |
| bootstrap_est | inf 5 % | 0.1105 | <0,001 | 0.004 | <0,001 |
| bootstrap_est | sup 5 % | 0.0963 | <0,001 | <0,001 | <0,001 |
| bootstrap_est | sup 1 % | 0.0218 | <0,001 | 0.041 | <0,001 |
| bootstrap_est_filtrado | inf 1 % | 0.0090 | 0.684 | 0.614 | 0.811 |
| bootstrap_est_filtrado | inf 5 % | 0.0488 | 0.829 | 0.248 | 0.501 |
| bootstrap_est_filtrado | sup 5 % | 0.0475 | 0.652 | 0.002 | 0.009 |
| bootstrap_est_filtrado | sup 1 % | 0.0083 | 0.500 | 0.640 | 0.714 |
| caminata_aleatoria | inf 1 % | 0.0103 | 0.913 | 0.564 | 0.842 |
| caminata_aleatoria | inf 5 % | 0.0501 | 0.986 | 0.002 | 0.007 |
| caminata_aleatoria | sup 5 % | 0.0584 | 0.136 | <0,001 | <0,001 |
| caminata_aleatoria | sup 1 % | 0.0257 | <0,001 | 0.003 | <0,001 |
| ewma_0.94 | inf 1 % | 0.0116 | 0.546 | 0.516 | 0.675 |
| ewma_0.94 | inf 5 % | 0.0443 | 0.294 | 0.590 | 0.499 |
| ewma_0.94 | sup 5 % | 0.0578 | 0.168 | <0,001 | <0,001 |
| ewma_0.94 | sup 1 % | 0.0225 | <0,001 | 0.238 | <0,001 |
| gjr_t | inf 1 % | 0.0116 | 0.546 | 0.202 | 0.369 |
| gjr_t | inf 5 % | 0.0591 | 0.109 | 0.494 | 0.219 |
| gjr_t | sup 5 % | 0.0751 | <0,001 | 0.148 | <0,001 |
| gjr_t | sup 1 % | 0.0161 | 0.027 | 0.366 | 0.058 |
| lightgbm_cuantiles | inf 1 % | 0.0128 | 0.280 | 0.470 | 0.430 |
| lightgbm_cuantiles | inf 5 % | 0.0636 | 0.018 | 0.898 | 0.061 |
| lightgbm_cuantiles | sup 5 % | 0.0604 | 0.069 | 0.325 | 0.117 |
| lightgbm_cuantiles | sup 1 % | 0.0180 | 0.004 | 0.311 | 0.010 |
| sim_hist_pond | inf 1 % | 0.0103 | 0.913 | 0.564 | 0.842 |
| sim_hist_pond | inf 5 % | 0.0572 | 0.204 | 0.014 | 0.022 |
| sim_hist_pond | sup 5 % | 0.0501 | 0.986 | <0,001 | <0,001 |
| sim_hist_pond | sup 1 % | 0.0128 | 0.280 | 0.025 | 0.045 |

### Model Confidence Set (α = 0,10)

Conjunto de modelos que, con 90 % de confianza, contiene al de menor CRPS esperado (Hansen, Lunde y Nason). Compara TODOS los modelos a la vez, líneas base incluidas, así que no premia al ganador de muchas pruebas por pares. Bootstrap estacionario, 5000 réplicas, bloque máx(2h, 10), estadístico de rango, semilla fija. p_mcs ≥ 0,10 ⇒ el modelo queda en el conjunto.

### h = 1

| modelo | CRPS | p_mcs | en el MCS |
|---|---|---|---|
| lightgbm_cuantiles | 0.4350 | 1.000 | **sí** |
| ewma_0.94 | 0.4406 | 0.005 | no |
| bootstrap_est_filtrado | 0.4415 | 0.005 | no |
| gjr_t | 0.4429 | 0.003 | no |
| sim_hist_pond | 0.4446 | 0.005 | no |
| caminata_aleatoria | 0.4460 | 0.001 | no |
| bootstrap_est | 0.4605 | <0,001 | no |

Conjunto superior en h=1 (1 de 7, n = 1557, bloque 10): `lightgbm_cuantiles`.

### h = 5

| modelo | CRPS | p_mcs | en el MCS |
|---|---|---|---|
| ewma_0.94 | 1.0783 | 1.000 | **sí** |
| caminata_aleatoria | 1.0819 | 0.709 | **sí** |
| sim_hist_pond | 1.0856 | 0.709 | **sí** |
| lightgbm_cuantiles | 1.0858 | 0.709 | **sí** |
| bootstrap_est_filtrado | 1.0863 | 0.709 | **sí** |
| gjr_t | 1.0931 | 0.001 | no |
| bootstrap_est | 1.1157 | <0,001 | no |

Conjunto superior en h=5 (5 de 7, n = 1557, bloque 10): `ewma_0.94`, `caminata_aleatoria`, `sim_hist_pond`, `lightgbm_cuantiles`, `bootstrap_est_filtrado`.

### h = 21

| modelo | CRPS | p_mcs | en el MCS |
|---|---|---|---|
| caminata_aleatoria | 2.1620 | 1.000 | **sí** |
| ewma_0.94 | 2.1822 | 0.319 | **sí** |
| gjr_t | 2.1941 | 0.263 | **sí** |
| bootstrap_est | 2.2057 | 0.319 | **sí** |
| sim_hist_pond | 2.2407 | 0.175 | **sí** |
| lightgbm_cuantiles | 2.2585 | 0.240 | **sí** |
| bootstrap_est_filtrado | 2.2746 | 0.175 | **sí** |

Conjunto superior en h=21 (7 de 7, n = 1557, bloque 42): `caminata_aleatoria`, `ewma_0.94`, `gjr_t`, `bootstrap_est`, `sim_hist_pond`, `lightgbm_cuantiles`, `bootstrap_est_filtrado`.

### h = 63

| modelo | CRPS | p_mcs | en el MCS |
|---|---|---|---|
| caminata_aleatoria | 3.5830 | 1.000 | **sí** |
| ewma_0.94 | 3.6250 | 0.498 | **sí** |
| gjr_t | 3.6730 | 0.260 | **sí** |
| bootstrap_est | 3.7011 | 0.498 | **sí** |
| bootstrap_est_filtrado | 4.0224 | 0.016 | no |
| sim_hist_pond | 4.0225 | 0.204 | **sí** |
| lightgbm_cuantiles | 4.0710 | 0.122 | **sí** |

Conjunto superior en h=63 (6 de 7, n = 1557, bloque 126): `caminata_aleatoria`, `ewma_0.94`, `gjr_t`, `bootstrap_est`, `sim_hist_pond`, `lightgbm_cuantiles`.

### Semáforo de Basilea (VaR al 99 %, h = 1)

Excepciones en ventanas móviles de 250 observaciones: verde 0-4, amarillo 5-9, rojo 10 o más (esperadas 2,5). Porcentaje de ventanas en cada zona. Cola inferior = caída del dólar; superior = alza.

| modelo | cola | verde | amarillo | rojo | máx. excepciones | media por ventana |
|---|---|---|---|---|---|---|
| bootstrap_est | inferior | 59.6 % | 37.5 % | 3.0 % | 11 | 3.83 |
| bootstrap_est | superior | 58.3 % | 19.5 % | 22.2 % | 16 | 5.61 |
| bootstrap_est_filtrado | inferior | 99.3 % | 0.7 % | 0.0 % | 5 | 1.92 |
| bootstrap_est_filtrado | superior | 100.0 % | 0.0 % | 0.0 % | 4 | 1.84 |
| caminata_aleatoria | inferior | 89.3 % | 10.7 % | 0.0 % | 6 | 2.12 |
| caminata_aleatoria | superior | 46.3 % | 28.6 % | 25.2 % | 16 | 6.30 |
| ewma_0.94 | inferior | 85.9 % | 14.1 % | 0.0 % | 6 | 2.65 |
| ewma_0.94 | superior | 37.5 % | 58.7 % | 3.7 % | 11 | 5.45 |
| gjr_t | inferior | 88.3 % | 11.7 % | 0.0 % | 6 | 2.44 |
| gjr_t | superior | 61.9 % | 38.1 % | 0.0 % | 7 | 3.86 |
| lightgbm_cuantiles | inferior | 81.3 % | 18.7 % | 0.0 % | 7 | 2.85 |
| lightgbm_cuantiles | superior | 57.6 % | 42.4 % | 0.0 % | 8 | 4.03 |
| sim_hist_pond | inferior | 99.3 % | 0.7 % | 0.0 % | 5 | 1.83 |
| sim_hist_pond | superior | 76.0 % | 24.0 % | 0.0 % | 6 | 2.69 |

### Expected Shortfall al 97,5 % y prueba Z2 de Acerbi-Székely (h = 1)

ES = promedio de la cola de probabilidad 2,5 % de cada pronóstico (rejilla de 25 cuantiles pedida en la misma corrida). Z2 = 1 − Σ y·I/(T·α·ES): vale 0 si VaR y ES son correctos y es negativo si el riesgo de cola está subestimado. «exceso» = promedio de y/ES en los días de violación (1 = el ES acierta la magnitud). Umbral de referencia del artículo: Z2 < −0,70 rechaza al 5 %. No hay p-valor exacto (no se guardan las simulaciones completas).

| modelo | cola | violaciones | esperadas | exceso | Z2 | al 5 % |
|---|---|---|---|---|---|---|
| bootstrap_est | inferior | 81 | 38.9 | 0.909 | -0.892 | **rechaza** |
| bootstrap_est | superior | 83 | 38.9 | 1.004 | -1.142 | **rechaza** |
| bootstrap_est_filtrado | inferior | 36 | 38.9 | 1.035 | 0.043 | no rechaza |
| bootstrap_est_filtrado | superior | 38 | 38.9 | 0.973 | 0.050 | no rechaza |
| caminata_aleatoria | inferior | 36 | 38.9 | 1.071 | 0.009 | no rechaza |
| caminata_aleatoria | superior | 60 | 38.9 | 1.175 | -0.812 | **rechaza** |
| ewma_0.94 | inferior | 37 | 38.9 | 1.122 | -0.067 | no rechaza |
| ewma_0.94 | superior | 52 | 38.9 | 1.143 | -0.527 | no rechaza |
| gjr_t | inferior | 49 | 38.9 | 1.043 | -0.313 | no rechaza |
| gjr_t | superior | 53 | 38.9 | 1.050 | -0.430 | no rechaza |
| sim_hist_pond | inferior | 51 | 38.9 | 1.002 | -0.312 | no rechaza |
| sim_hist_pond | superior | 42 | 38.9 | 1.071 | -0.156 | no rechaza |

ES «no aplica»:
- `lightgbm_cuantiles`: no aplica: entrena un modelo por nivel solo para los 11 niveles del protocolo; un cuantil del 0,25 % se apoyaría en muy pocas observaciones por nivel.

### Uniformidad del PIT

Ji-cuadrado sobre las 12 casillas que definen los 11 cuantiles (si el pronóstico está calibrado, cada casilla recibe su probabilidad nominal). A h = 1 es exacta; a h > 1 las observaciones se traslapan: se usa n efectivo = n/h, se fusionan casillas extremas con menos de 5 esperadas y el p-valor es **aproximado**. p < 0,05 rechaza la calibración.

| modelo | p (h=1) | p (h=5), aprox. | p (h=21), aprox. | p (h=63), aprox. |
|---|---|---|---|---|
| bootstrap_est | <0,001 | <0,001 | 0.289 | 0.489 |
| bootstrap_est_filtrado | 0.034 | 0.619 | 0.203 | 0.172 |
| caminata_aleatoria | <0,001 | 0.587 | 0.990 | 0.992 |
| ewma_0.94 | <0,001 | 0.075 | 0.957 | 0.990 |
| gjr_t | <0,001 | <0,001 | 0.328 | 0.464 |
| lightgbm_cuantiles | 0.013 | 0.567 | 0.883 | 0.733 |
| sim_hist_pond | 0.659 | 0.994 | 0.950 | 0.929 |

![PIT por casillas](figs/prueba_multidivisa_CNY_pit.png)

Figura: frecuencia observada sobre nominal por casilla, para el modelo de menor CRPS en cada horizonte. 1 = calibrado; barras extremas > 1 = colas subcubiertas.

### Acierto direccional (h = 1, diagnóstico)

Signo de la mediana pronosticada contra el signo del rendimiento observado (se descartan los ceros). Binomial: H0 acierto = 50 %. Pesaran-Timmermann (PT): descuenta el acierto que se logra por predecir siempre el signo más frecuente. Se reporta, no se optimiza. En los modelos de media cero que simulan, la mediana es ruido de simulación: su acierto ronda el 50 % por construcción. «no aplica» = mediana siempre cero o de un solo signo.

| modelo | acierto | n | p binomial | PT S | p PT |
|---|---|---|---|---|---|
| bootstrap_est | 48.4 % | 1553 | 0.205 | 0.89 | 0.186 |
| bootstrap_est_filtrado | 48.4 % | 1553 | 0.205 | 0.89 | 0.186 |
| caminata_aleatoria | no aplica | 0 | — | — | — |
| ewma_0.94 | no aplica | 0 | — | — | — |
| gjr_t | 50.0 % | 1557 | 1.000 | 0.04 | 0.485 |
| lightgbm_cuantiles | 54.9 % | 1557 | <0,001 | 3.78 | <0,001 |
| sim_hist_pond | 52.5 % | 1557 | 0.048 | 1.80 | 0.036 |

### Horizontes largos (h = 126 y 252): cobertura con n efectivo

Corrida aparte (runs/backtest_largo/). Los orígenes diarios se traslapan casi por completo: la evidencia equivale a n/h ventanas independientes. Se reporta la cobertura observada y el intervalo binomial exacto del 95 % con n efectivo. Es **descriptivo**: «compatible» solo dice que el nominal cae en un intervalo muy ancho. Sin MCS ni Diebold-Mariano a estos horizontes (N1).

| modelo | h | intervalo | cobertura | n | n efectivo | IC 95 % (n ef.) | compatible | CRPS (descr.) |
|---|---|---|---|---|---|---|---|---|
| bootstrap_est | 126 | 90 % | 0.905 | 1368 | 11 | 0.59 – 1.00 | sí | 4.836 |
| bootstrap_est | 126 | 95 % | 0.950 | 1368 | 11 | 0.59 – 1.00 | sí | 4.836 |
| bootstrap_est | 252 | 90 % | 0.895 | 1368 | 5 | 0.28 – 0.99 | sí | 7.520 |
| bootstrap_est | 252 | 95 % | 1.000 | 1368 | 5 | 0.48 – 1.00 | sí | 7.520 |
| bootstrap_est_filtrado | 126 | 90 % | 0.925 | 1368 | 11 | 0.59 – 1.00 | sí | 5.699 |
| bootstrap_est_filtrado | 126 | 95 % | 0.968 | 1368 | 11 | 0.72 – 1.00 | sí | 5.699 |
| bootstrap_est_filtrado | 252 | 90 % | 0.912 | 1368 | 5 | 0.48 – 1.00 | sí | 9.803 |
| bootstrap_est_filtrado | 252 | 95 % | 1.000 | 1368 | 5 | 0.48 – 1.00 | sí | 9.803 |
| caminata_aleatoria | 126 | 90 % | 0.914 | 1368 | 11 | 0.59 – 1.00 | sí | 4.652 |
| caminata_aleatoria | 126 | 95 % | 0.947 | 1368 | 11 | 0.59 – 1.00 | sí | 4.652 |
| caminata_aleatoria | 252 | 90 % | 0.924 | 1368 | 5 | 0.48 – 1.00 | sí | 6.694 |
| caminata_aleatoria | 252 | 95 % | 0.979 | 1368 | 5 | 0.48 – 1.00 | sí | 6.694 |
| ewma_0.94 | 126 | 90 % | 0.874 | 1368 | 11 | 0.59 – 1.00 | sí | 4.679 |
| ewma_0.94 | 126 | 95 % | 0.948 | 1368 | 11 | 0.59 – 1.00 | sí | 4.679 |
| ewma_0.94 | 252 | 90 % | 0.898 | 1368 | 5 | 0.28 – 0.99 | sí | 6.845 |
| ewma_0.94 | 252 | 95 % | 0.972 | 1368 | 5 | 0.48 – 1.00 | sí | 6.845 |
| gjr_t | 126 | 90 % | 0.816 | 1368 | 11 | 0.48 – 0.98 | sí | 4.721 |
| gjr_t | 126 | 95 % | 0.937 | 1368 | 11 | 0.59 – 1.00 | sí | 4.721 |
| gjr_t | 252 | 90 % | 0.806 | 1368 | 5 | 0.28 – 0.99 | sí | 7.049 |
| gjr_t | 252 | 95 % | 0.944 | 1368 | 5 | 0.48 – 1.00 | sí | 7.049 |
| sim_hist_pond | 126 | 90 % | 0.765 | 1368 | 11 | 0.39 – 0.94 | sí | 5.732 |
| sim_hist_pond | 126 | 95 % | 0.816 | 1368 | 11 | 0.48 – 0.98 | sí | 5.732 |
| sim_hist_pond | 252 | 90 % | 0.772 | 1368 | 5 | 0.28 – 0.99 | sí | 8.430 |
| sim_hist_pond | 252 | 95 % | 0.793 | 1368 | 5 | 0.28 – 0.99 | sí | 8.430 |

## CHF/COP (descriptivo)

### CHF, h = 1

| modelo | CRPS | CRPS/sim_hist_pond | cob90 | cob95 | cob98 |
|---|---|---|---|---|---|
| lightgbm_cuantiles | 0.4627 | 0.988 | 0.886 | 0.942 | 0.973 |
| gjr_t | 0.4638 | 0.991 | 0.886 | 0.945 | 0.981 |
| bootstrap_est_filtrado | 0.4652 | 0.994 | 0.892 | 0.950 | 0.981 |
| ewma_0.94 | 0.4661 | 0.996 | 0.890 | 0.937 | 0.969 |
| bootstrap_est | 0.4679 | 0.999 | 0.897 | 0.948 | 0.979 |
| sim_hist_pond | 0.4682 | 1.000 | 0.895 | 0.943 | 0.978 |
| caminata_aleatoria | 0.4697 | 1.003 | 0.915 | 0.944 | 0.970 |

Por episodio:

| modelo | CRPS normal | cob95 normal | CRPS covid_2020 | cob95 covid_2020 | CRPS estres_2022 | cob95 estres_2022 |
|---|---|---|---|---|---|---|
| bootstrap_est | 0.4345 | 0.962 | 0.7844 | 0.826 | 0.5918 | 0.885 |
| bootstrap_est_filtrado | 0.4340 | 0.950 | 0.7640 | 0.930 | 0.5790 | 0.964 |
| caminata_aleatoria | 0.4373 | 0.960 | 0.7767 | 0.826 | 0.5897 | 0.863 |
| ewma_0.94 | 0.4343 | 0.937 | 0.7699 | 0.930 | 0.5834 | 0.942 |
| gjr_t | 0.4329 | 0.949 | 0.7562 | 0.907 | 0.5792 | 0.935 |
| lightgbm_cuantiles | 0.4319 | 0.941 | 0.7540 | 0.919 | 0.5769 | 0.964 |
| sim_hist_pond | 0.4343 | 0.954 | 0.7881 | 0.826 | 0.5945 | 0.906 |

n por grupo: normal = 1332, covid_2020 = 86, estres_2022 = 139

### CHF, h = 5

| modelo | CRPS | CRPS/sim_hist_pond | cob90 | cob95 | cob98 |
|---|---|---|---|---|---|
| gjr_t | 1.1412 | 0.986 | 0.861 | 0.936 | 0.971 |
| ewma_0.94 | 1.1450 | 0.989 | 0.864 | 0.919 | 0.953 |
| bootstrap_est_filtrado | 1.1458 | 0.990 | 0.895 | 0.949 | 0.974 |
| caminata_aleatoria | 1.1474 | 0.991 | 0.887 | 0.932 | 0.970 |
| bootstrap_est | 1.1499 | 0.993 | 0.882 | 0.943 | 0.980 |
| lightgbm_cuantiles | 1.1506 | 0.994 | 0.871 | 0.923 | 0.966 |
| sim_hist_pond | 1.1579 | 1.000 | 0.888 | 0.932 | 0.970 |

Por episodio:

| modelo | CRPS normal | cob95 normal | CRPS covid_2020 | cob95 covid_2020 | CRPS estres_2022 | cob95 estres_2022 |
|---|---|---|---|---|---|---|
| bootstrap_est | 1.0669 | 0.958 | 2.0505 | 0.802 | 1.3881 | 0.892 |
| bootstrap_est_filtrado | 1.0662 | 0.951 | 2.0522 | 0.884 | 1.3477 | 0.964 |
| caminata_aleatoria | 1.0622 | 0.950 | 2.0384 | 0.779 | 1.4125 | 0.856 |
| ewma_0.94 | 1.0611 | 0.921 | 2.0568 | 0.872 | 1.3841 | 0.928 |
| gjr_t | 1.0587 | 0.941 | 2.0448 | 0.837 | 1.3719 | 0.942 |
| lightgbm_cuantiles | 1.0714 | 0.925 | 1.9838 | 0.860 | 1.3946 | 0.942 |
| sim_hist_pond | 1.0714 | 0.946 | 2.0916 | 0.756 | 1.4093 | 0.906 |

n por grupo: normal = 1332, covid_2020 = 86, estres_2022 = 139

### CHF, h = 21

| modelo | CRPS | CRPS/sim_hist_pond | cob90 | cob95 | cob98 |
|---|---|---|---|---|---|
| caminata_aleatoria | 2.4009 | 0.961 | 0.879 | 0.921 | 0.950 |
| gjr_t | 2.4114 | 0.966 | 0.859 | 0.913 | 0.952 |
| bootstrap_est | 2.4145 | 0.967 | 0.890 | 0.929 | 0.956 |
| ewma_0.94 | 2.4423 | 0.978 | 0.848 | 0.895 | 0.931 |
| bootstrap_est_filtrado | 2.4580 | 0.984 | 0.889 | 0.929 | 0.956 |
| sim_hist_pond | 2.4974 | 1.000 | 0.863 | 0.906 | 0.930 |
| lightgbm_cuantiles | 2.5049 | 1.003 | 0.831 | 0.890 | 0.931 |

Por episodio:

| modelo | CRPS normal | cob95 normal | CRPS covid_2020 | cob95 covid_2020 | CRPS estres_2022 | cob95 estres_2022 |
|---|---|---|---|---|---|---|
| bootstrap_est | 2.2641 | 0.944 | 3.6015 | 0.791 | 3.1211 | 0.878 |
| bootstrap_est_filtrado | 2.2941 | 0.935 | 3.9588 | 0.872 | 3.1008 | 0.914 |
| caminata_aleatoria | 2.2302 | 0.938 | 3.5750 | 0.837 | 3.3103 | 0.806 |
| ewma_0.94 | 2.2558 | 0.902 | 3.8687 | 0.872 | 3.3472 | 0.842 |
| gjr_t | 2.2323 | 0.924 | 3.7151 | 0.849 | 3.3207 | 0.849 |
| lightgbm_cuantiles | 2.3314 | 0.887 | 3.6381 | 0.849 | 3.4666 | 0.942 |
| sim_hist_pond | 2.3143 | 0.922 | 3.9638 | 0.709 | 3.3454 | 0.871 |

n por grupo: normal = 1332, covid_2020 = 86, estres_2022 = 139

### CHF, h = 63

| modelo | CRPS | CRPS/sim_hist_pond | cob90 | cob95 | cob98 |
|---|---|---|---|---|---|
| caminata_aleatoria | 4.0077 | 0.880 | 0.900 | 0.938 | 0.971 |
| gjr_t | 4.0320 | 0.885 | 0.875 | 0.937 | 0.967 |
| bootstrap_est | 4.0939 | 0.899 | 0.909 | 0.945 | 0.968 |
| ewma_0.94 | 4.1280 | 0.906 | 0.859 | 0.915 | 0.942 |
| bootstrap_est_filtrado | 4.1962 | 0.921 | 0.927 | 0.954 | 0.977 |
| sim_hist_pond | 4.5548 | 1.000 | 0.779 | 0.828 | 0.896 |
| lightgbm_cuantiles | 4.6263 | 1.016 | 0.791 | 0.870 | 0.931 |

Por episodio:

| modelo | CRPS normal | cob95 normal | CRPS covid_2020 | cob95 covid_2020 | CRPS estres_2022 | cob95 estres_2022 |
|---|---|---|---|---|---|---|
| bootstrap_est | 4.1083 | 0.935 | 3.2321 | 1.000 | 4.4883 | 1.000 |
| bootstrap_est_filtrado | 4.2279 | 0.946 | 3.7168 | 1.000 | 4.1890 | 1.000 |
| caminata_aleatoria | 3.9220 | 0.939 | 3.2747 | 1.000 | 5.2818 | 0.885 |
| ewma_0.94 | 4.0283 | 0.905 | 3.8617 | 0.988 | 5.2480 | 0.964 |
| gjr_t | 3.9311 | 0.935 | 3.3509 | 1.000 | 5.4204 | 0.921 |
| lightgbm_cuantiles | 4.5693 | 0.859 | 3.5078 | 1.000 | 5.8648 | 0.892 |
| sim_hist_pond | 4.5790 | 0.830 | 3.5548 | 0.779 | 4.9420 | 0.835 |

n por grupo: normal = 1332, covid_2020 = 86, estres_2022 = 139

### CHF: VaR al 95 % y 99 % en ambas colas, h = 1 (Kupiec y Christoffersen)

Cola inf = caída de la divisa frente al peso; sup = alza.

| modelo | cola | tasa | p_uc | p_ind | p_cc |
|---|---|---|---|---|---|
| bootstrap_est | inf 1 % | 0.0077 | 0.343 | 0.666 | 0.582 |
| bootstrap_est | inf 5 % | 0.0507 | 0.894 | 0.326 | 0.612 |
| bootstrap_est | sup 5 % | 0.0520 | 0.716 | <0,001 | <0,001 |
| bootstrap_est | sup 1 % | 0.0135 | 0.189 | <0,001 | <0,001 |
| bootstrap_est_filtrado | inf 1 % | 0.0058 | 0.069 | 0.746 | 0.182 |
| bootstrap_est_filtrado | inf 5 % | 0.0514 | 0.803 | 0.355 | 0.632 |
| bootstrap_est_filtrado | sup 5 % | 0.0565 | 0.247 | 0.033 | 0.053 |
| bootstrap_est_filtrado | sup 1 % | 0.0135 | 0.189 | 0.286 | 0.239 |
| caminata_aleatoria | inf 1 % | 0.0090 | 0.684 | 0.614 | 0.811 |
| caminata_aleatoria | inf 5 % | 0.0340 | 0.002 | 0.398 | 0.006 |
| caminata_aleatoria | sup 5 % | 0.0514 | 0.803 | <0,001 | <0,001 |
| caminata_aleatoria | sup 1 % | 0.0212 | <0,001 | <0,001 | <0,001 |
| ewma_0.94 | inf 1 % | 0.0077 | 0.343 | 0.666 | 0.582 |
| ewma_0.94 | inf 5 % | 0.0469 | 0.569 | 0.400 | 0.597 |
| ewma_0.94 | sup 5 % | 0.0629 | 0.024 | 0.058 | 0.013 |
| ewma_0.94 | sup 1 % | 0.0238 | <0,001 | 0.001 | <0,001 |
| gjr_t | inf 1 % | 0.0058 | 0.069 | 0.746 | 0.182 |
| gjr_t | inf 5 % | 0.0475 | 0.652 | 0.433 | 0.664 |
| gjr_t | sup 5 % | 0.0668 | 0.004 | 0.059 | 0.003 |
| gjr_t | sup 1 % | 0.0128 | 0.280 | 0.256 | 0.293 |
| lightgbm_cuantiles | inf 1 % | 0.0096 | 0.884 | 0.133 | 0.320 |
| lightgbm_cuantiles | inf 5 % | 0.0546 | 0.412 | 0.391 | 0.495 |
| lightgbm_cuantiles | sup 5 % | 0.0597 | 0.087 | 0.530 | 0.190 |
| lightgbm_cuantiles | sup 1 % | 0.0173 | 0.008 | 0.491 | 0.024 |
| sim_hist_pond | inf 1 % | 0.0109 | 0.720 | 0.540 | 0.777 |
| sim_hist_pond | inf 5 % | 0.0565 | 0.247 | 0.012 | 0.022 |
| sim_hist_pond | sup 5 % | 0.0488 | 0.829 | <0,001 | <0,001 |
| sim_hist_pond | sup 1 % | 0.0116 | 0.546 | 0.016 | 0.045 |

### Model Confidence Set (α = 0,10)

Conjunto de modelos que, con 90 % de confianza, contiene al de menor CRPS esperado (Hansen, Lunde y Nason). Compara TODOS los modelos a la vez, líneas base incluidas, así que no premia al ganador de muchas pruebas por pares. Bootstrap estacionario, 5000 réplicas, bloque máx(2h, 10), estadístico de rango, semilla fija. p_mcs ≥ 0,10 ⇒ el modelo queda en el conjunto.

### h = 1

| modelo | CRPS | p_mcs | en el MCS |
|---|---|---|---|
| lightgbm_cuantiles | 0.4627 | 1.000 | **sí** |
| gjr_t | 0.4638 | 0.359 | **sí** |
| bootstrap_est_filtrado | 0.4652 | 0.136 | **sí** |
| ewma_0.94 | 0.4661 | 0.054 | no |
| bootstrap_est | 0.4679 | 0.136 | **sí** |
| sim_hist_pond | 0.4682 | 0.136 | **sí** |
| caminata_aleatoria | 0.4697 | 0.023 | no |

Conjunto superior en h=1 (5 de 7, n = 1557, bloque 10): `lightgbm_cuantiles`, `gjr_t`, `bootstrap_est_filtrado`, `bootstrap_est`, `sim_hist_pond`.

### h = 5

| modelo | CRPS | p_mcs | en el MCS |
|---|---|---|---|
| gjr_t | 1.1412 | 1.000 | **sí** |
| ewma_0.94 | 1.1450 | 0.694 | **sí** |
| bootstrap_est_filtrado | 1.1458 | 0.694 | **sí** |
| caminata_aleatoria | 1.1474 | 0.694 | **sí** |
| bootstrap_est | 1.1499 | 0.479 | **sí** |
| lightgbm_cuantiles | 1.1506 | 0.694 | **sí** |
| sim_hist_pond | 1.1579 | 0.186 | **sí** |

Conjunto superior en h=5 (7 de 7, n = 1557, bloque 10): `gjr_t`, `ewma_0.94`, `bootstrap_est_filtrado`, `caminata_aleatoria`, `bootstrap_est`, `lightgbm_cuantiles`, `sim_hist_pond`.

### h = 21

| modelo | CRPS | p_mcs | en el MCS |
|---|---|---|---|
| caminata_aleatoria | 2.4009 | 1.000 | **sí** |
| gjr_t | 2.4114 | 0.685 | **sí** |
| bootstrap_est | 2.4145 | 0.685 | **sí** |
| ewma_0.94 | 2.4423 | 0.056 | no |
| bootstrap_est_filtrado | 2.4580 | 0.140 | **sí** |
| sim_hist_pond | 2.4974 | 0.056 | no |
| lightgbm_cuantiles | 2.5049 | 0.207 | **sí** |

Conjunto superior en h=21 (5 de 7, n = 1557, bloque 42): `caminata_aleatoria`, `gjr_t`, `bootstrap_est`, `bootstrap_est_filtrado`, `lightgbm_cuantiles`.

### h = 63

| modelo | CRPS | p_mcs | en el MCS |
|---|---|---|---|
| caminata_aleatoria | 4.0077 | 1.000 | **sí** |
| gjr_t | 4.0320 | 0.531 | **sí** |
| bootstrap_est | 4.0939 | 0.531 | **sí** |
| ewma_0.94 | 4.1280 | 0.093 | no |
| bootstrap_est_filtrado | 4.1962 | 0.167 | **sí** |
| sim_hist_pond | 4.5548 | 0.040 | no |
| lightgbm_cuantiles | 4.6263 | 0.040 | no |

Conjunto superior en h=63 (4 de 7, n = 1557, bloque 126): `caminata_aleatoria`, `gjr_t`, `bootstrap_est`, `bootstrap_est_filtrado`.

### Semáforo de Basilea (VaR al 99 %, h = 1)

Excepciones en ventanas móviles de 250 observaciones: verde 0-4, amarillo 5-9, rojo 10 o más (esperadas 2,5). Porcentaje de ventanas en cada zona. Cola inferior = caída del dólar; superior = alza.

| modelo | cola | verde | amarillo | rojo | máx. excepciones | media por ventana |
|---|---|---|---|---|---|---|
| bootstrap_est | inferior | 96.3 % | 3.7 % | 0.0 % | 5 | 1.50 |
| bootstrap_est | superior | 71.6 % | 28.4 % | 0.0 % | 8 | 3.12 |
| bootstrap_est_filtrado | inferior | 100.0 % | 0.0 % | 0.0 % | 3 | 1.41 |
| bootstrap_est_filtrado | superior | 76.2 % | 23.8 % | 0.0 % | 7 | 3.21 |
| caminata_aleatoria | inferior | 96.3 % | 3.7 % | 0.0 % | 5 | 1.71 |
| caminata_aleatoria | superior | 52.7 % | 35.6 % | 11.7 % | 11 | 4.97 |
| ewma_0.94 | inferior | 100.0 % | 0.0 % | 0.0 % | 4 | 1.89 |
| ewma_0.94 | superior | 18.3 % | 76.8 % | 4.8 % | 10 | 5.96 |
| gjr_t | inferior | 100.0 % | 0.0 % | 0.0 % | 3 | 1.18 |
| gjr_t | superior | 71.4 % | 28.6 % | 0.0 % | 8 | 3.22 |
| lightgbm_cuantiles | inferior | 89.8 % | 10.2 % | 0.0 % | 5 | 2.31 |
| lightgbm_cuantiles | superior | 54.4 % | 45.6 % | 0.0 % | 8 | 4.35 |
| sim_hist_pond | inferior | 96.3 % | 3.7 % | 0.0 % | 6 | 2.13 |
| sim_hist_pond | superior | 94.0 % | 6.0 % | 0.0 % | 6 | 2.21 |

### Expected Shortfall al 97,5 % y prueba Z2 de Acerbi-Székely (h = 1)

ES = promedio de la cola de probabilidad 2,5 % de cada pronóstico (rejilla de 25 cuantiles pedida en la misma corrida). Z2 = 1 − Σ y·I/(T·α·ES): vale 0 si VaR y ES son correctos y es negativo si el riesgo de cola está subestimado. «exceso» = promedio de y/ES en los días de violación (1 = el ES acierta la magnitud). Umbral de referencia del artículo: Z2 < −0,70 rechaza al 5 %. No hay p-valor exacto (no se guardan las simulaciones completas).

| modelo | cola | violaciones | esperadas | exceso | Z2 | al 5 % |
|---|---|---|---|---|---|---|
| bootstrap_est | inferior | 34 | 38.9 | 0.981 | 0.143 | no rechaza |
| bootstrap_est | superior | 47 | 38.9 | 1.021 | -0.233 | no rechaza |
| bootstrap_est_filtrado | inferior | 35 | 38.9 | 1.027 | 0.077 | no rechaza |
| bootstrap_est_filtrado | superior | 43 | 38.9 | 1.019 | -0.126 | no rechaza |
| caminata_aleatoria | inferior | 30 | 38.9 | 1.093 | 0.158 | no rechaza |
| caminata_aleatoria | superior | 57 | 38.9 | 1.167 | -0.709 | **rechaza** |
| ewma_0.94 | inferior | 35 | 38.9 | 1.104 | 0.007 | no rechaza |
| ewma_0.94 | superior | 63 | 38.9 | 1.137 | -0.841 | **rechaza** |
| gjr_t | inferior | 30 | 38.9 | 1.018 | 0.215 | no rechaza |
| gjr_t | superior | 55 | 38.9 | 1.020 | -0.441 | no rechaza |
| sim_hist_pond | inferior | 46 | 38.9 | 1.047 | -0.237 | no rechaza |
| sim_hist_pond | superior | 43 | 38.9 | 1.018 | -0.124 | no rechaza |

ES «no aplica»:
- `lightgbm_cuantiles`: no aplica: entrena un modelo por nivel solo para los 11 niveles del protocolo; un cuantil del 0,25 % se apoyaría en muy pocas observaciones por nivel.

### Uniformidad del PIT

Ji-cuadrado sobre las 12 casillas que definen los 11 cuantiles (si el pronóstico está calibrado, cada casilla recibe su probabilidad nominal). A h = 1 es exacta; a h > 1 las observaciones se traslapan: se usa n efectivo = n/h, se fusionan casillas extremas con menos de 5 esperadas y el p-valor es **aproximado**. p < 0,05 rechaza la calibración.

| modelo | p (h=1) | p (h=5), aprox. | p (h=21), aprox. | p (h=63), aprox. |
|---|---|---|---|---|
| bootstrap_est | 0.334 | 0.818 | 0.934 | 0.722 |
| bootstrap_est_filtrado | 0.117 | 0.963 | 0.718 | 0.641 |
| caminata_aleatoria | <0,001 | 0.867 | 0.932 | 0.899 |
| ewma_0.94 | <0,001 | 0.337 | 0.892 | 0.878 |
| gjr_t | 0.018 | 0.565 | 0.950 | 0.825 |
| lightgbm_cuantiles | 0.066 | 0.468 | 0.577 | 0.190 |
| sim_hist_pond | 0.917 | 0.966 | 0.887 | 0.766 |

![PIT por casillas](figs/prueba_multidivisa_CHF_pit.png)

Figura: frecuencia observada sobre nominal por casilla, para el modelo de menor CRPS en cada horizonte. 1 = calibrado; barras extremas > 1 = colas subcubiertas.

### Acierto direccional (h = 1, diagnóstico)

Signo de la mediana pronosticada contra el signo del rendimiento observado (se descartan los ceros). Binomial: H0 acierto = 50 %. Pesaran-Timmermann (PT): descuenta el acierto que se logra por predecir siempre el signo más frecuente. Se reporta, no se optimiza. En los modelos de media cero que simulan, la mediana es ruido de simulación: su acierto ronda el 50 % por construcción. «no aplica» = mediana siempre cero o de un solo signo.

| modelo | acierto | n | p binomial | PT S | p PT |
|---|---|---|---|---|---|
| bootstrap_est | 51.3 % | 1555 | 0.310 | 1.87 | 0.031 |
| bootstrap_est_filtrado | 51.4 % | 1555 | 0.287 | 1.92 | 0.027 |
| caminata_aleatoria | no aplica | 0 | — | — | — |
| ewma_0.94 | no aplica | 0 | — | — | — |
| gjr_t | 50.0 % | 1557 | 1.000 | -0.01 | 0.504 |
| lightgbm_cuantiles | 51.8 % | 1557 | 0.156 | 1.51 | 0.065 |
| sim_hist_pond | 50.5 % | 1557 | 0.685 | 0.38 | 0.352 |

### Horizontes largos (h = 126 y 252): cobertura con n efectivo

Corrida aparte (runs/backtest_largo/). Los orígenes diarios se traslapan casi por completo: la evidencia equivale a n/h ventanas independientes. Se reporta la cobertura observada y el intervalo binomial exacto del 95 % con n efectivo. Es **descriptivo**: «compatible» solo dice que el nominal cae en un intervalo muy ancho. Sin MCS ni Diebold-Mariano a estos horizontes (N1).

| modelo | h | intervalo | cobertura | n | n efectivo | IC 95 % (n ef.) | compatible | CRPS (descr.) |
|---|---|---|---|---|---|---|---|---|
| bootstrap_est | 126 | 90 % | 0.942 | 1368 | 11 | 0.59 – 1.00 | sí | 4.880 |
| bootstrap_est | 126 | 95 % | 0.974 | 1368 | 11 | 0.72 – 1.00 | sí | 4.880 |
| bootstrap_est | 252 | 90 % | 0.879 | 1368 | 5 | 0.28 – 0.99 | sí | 7.253 |
| bootstrap_est | 252 | 95 % | 0.911 | 1368 | 5 | 0.48 – 1.00 | sí | 7.253 |
| bootstrap_est_filtrado | 126 | 90 % | 0.969 | 1368 | 11 | 0.72 – 1.00 | sí | 5.075 |
| bootstrap_est_filtrado | 126 | 95 % | 1.000 | 1368 | 11 | 0.72 – 1.00 | sí | 5.075 |
| bootstrap_est_filtrado | 252 | 90 % | 0.904 | 1368 | 5 | 0.48 – 1.00 | sí | 7.686 |
| bootstrap_est_filtrado | 252 | 95 % | 0.942 | 1368 | 5 | 0.48 – 1.00 | sí | 7.686 |
| caminata_aleatoria | 126 | 90 % | 0.934 | 1368 | 11 | 0.59 – 1.00 | sí | 4.822 |
| caminata_aleatoria | 126 | 95 % | 0.966 | 1368 | 11 | 0.72 – 1.00 | sí | 4.822 |
| caminata_aleatoria | 252 | 90 % | 0.942 | 1368 | 5 | 0.48 – 1.00 | sí | 6.782 |
| caminata_aleatoria | 252 | 95 % | 0.995 | 1368 | 5 | 0.48 – 1.00 | sí | 6.782 |
| ewma_0.94 | 126 | 90 % | 0.887 | 1368 | 11 | 0.59 – 1.00 | sí | 4.909 |
| ewma_0.94 | 126 | 95 % | 0.907 | 1368 | 11 | 0.59 – 1.00 | sí | 4.909 |
| ewma_0.94 | 252 | 90 % | 0.853 | 1368 | 5 | 0.28 – 0.99 | sí | 7.152 |
| ewma_0.94 | 252 | 95 % | 0.894 | 1368 | 5 | 0.28 – 0.99 | sí | 7.152 |
| gjr_t | 126 | 90 % | 0.920 | 1368 | 11 | 0.59 – 1.00 | sí | 4.811 |
| gjr_t | 126 | 95 % | 0.969 | 1368 | 11 | 0.72 – 1.00 | sí | 4.811 |
| gjr_t | 252 | 90 % | 0.922 | 1368 | 5 | 0.48 – 1.00 | sí | 6.822 |
| gjr_t | 252 | 95 % | 0.971 | 1368 | 5 | 0.48 – 1.00 | sí | 6.822 |
| sim_hist_pond | 126 | 90 % | 0.721 | 1368 | 11 | 0.39 – 0.94 | sí | 6.234 |
| sim_hist_pond | 126 | 95 % | 0.795 | 1368 | 11 | 0.48 – 0.98 | sí | 6.234 |
| sim_hist_pond | 252 | 90 % | 0.676 | 1368 | 5 | 0.15 – 0.95 | sí | 8.729 |
| sim_hist_pond | 252 | 95 % | 0.796 | 1368 | 5 | 0.28 – 0.99 | sí | 8.729 |

## BRL/COP (descriptivo)

### BRL, h = 1

| modelo | CRPS | CRPS/sim_hist_pond | cob90 | cob95 | cob98 |
|---|---|---|---|---|---|
| lightgbm_cuantiles | 0.5093 | 0.991 | 0.886 | 0.935 | 0.972 |
| bootstrap_est_filtrado | 0.5096 | 0.992 | 0.897 | 0.949 | 0.982 |
| ewma_0.94 | 0.5097 | 0.992 | 0.897 | 0.940 | 0.969 |
| gjr_t | 0.5109 | 0.994 | 0.891 | 0.936 | 0.977 |
| sim_hist_pond | 0.5138 | 1.000 | 0.895 | 0.948 | 0.977 |
| caminata_aleatoria | 0.5151 | 1.002 | 0.914 | 0.953 | 0.975 |
| bootstrap_est | 0.5176 | 1.007 | 0.885 | 0.950 | 0.986 |

Por episodio:

| modelo | CRPS normal | cob95 normal | CRPS covid_2020 | cob95 covid_2020 | CRPS estres_2022 | cob95 estres_2022 |
|---|---|---|---|---|---|---|
| bootstrap_est | 0.4722 | 0.967 | 0.8249 | 0.837 | 0.7620 | 0.856 |
| bootstrap_est_filtrado | 0.4690 | 0.953 | 0.7731 | 0.930 | 0.7356 | 0.928 |
| caminata_aleatoria | 0.4736 | 0.970 | 0.7924 | 0.826 | 0.7409 | 0.871 |
| ewma_0.94 | 0.4689 | 0.943 | 0.7725 | 0.907 | 0.7377 | 0.928 |
| gjr_t | 0.4701 | 0.940 | 0.7762 | 0.919 | 0.7370 | 0.914 |
| lightgbm_cuantiles | 0.4688 | 0.938 | 0.7733 | 0.907 | 0.7343 | 0.921 |
| sim_hist_pond | 0.4707 | 0.965 | 0.8148 | 0.814 | 0.7410 | 0.863 |

n por grupo: normal = 1332, covid_2020 = 86, estres_2022 = 139

### BRL, h = 5

| modelo | CRPS | CRPS/sim_hist_pond | cob90 | cob95 | cob98 |
|---|---|---|---|---|---|
| ewma_0.94 | 1.1155 | 0.991 | 0.899 | 0.944 | 0.964 |
| bootstrap_est_filtrado | 1.1159 | 0.991 | 0.920 | 0.956 | 0.983 |
| gjr_t | 1.1167 | 0.992 | 0.893 | 0.943 | 0.976 |
| lightgbm_cuantiles | 1.1256 | 1.000 | 0.877 | 0.936 | 0.967 |
| sim_hist_pond | 1.1261 | 1.000 | 0.888 | 0.941 | 0.968 |
| bootstrap_est | 1.1276 | 1.001 | 0.899 | 0.955 | 0.986 |
| caminata_aleatoria | 1.1301 | 1.003 | 0.917 | 0.945 | 0.973 |

Por episodio:

| modelo | CRPS normal | cob95 normal | CRPS covid_2020 | cob95 covid_2020 | CRPS estres_2022 | cob95 estres_2022 |
|---|---|---|---|---|---|---|
| bootstrap_est | 0.9881 | 0.978 | 2.2388 | 0.767 | 1.7770 | 0.849 |
| bootstrap_est_filtrado | 0.9890 | 0.965 | 2.0979 | 0.895 | 1.7235 | 0.906 |
| caminata_aleatoria | 0.9988 | 0.971 | 2.1675 | 0.721 | 1.7465 | 0.842 |
| ewma_0.94 | 0.9871 | 0.955 | 2.1141 | 0.837 | 1.7275 | 0.906 |
| gjr_t | 0.9887 | 0.951 | 2.1253 | 0.872 | 1.7189 | 0.906 |
| lightgbm_cuantiles | 1.0012 | 0.948 | 2.1520 | 0.814 | 1.6829 | 0.892 |
| sim_hist_pond | 0.9914 | 0.962 | 2.2076 | 0.733 | 1.7477 | 0.871 |

n por grupo: normal = 1332, covid_2020 = 86, estres_2022 = 139

### BRL, h = 21

| modelo | CRPS | CRPS/sim_hist_pond | cob90 | cob95 | cob98 |
|---|---|---|---|---|---|
| gjr_t | 2.1356 | 0.973 | 0.903 | 0.963 | 0.994 |
| ewma_0.94 | 2.1382 | 0.974 | 0.905 | 0.953 | 0.983 |
| bootstrap_est | 2.1459 | 0.977 | 0.901 | 0.947 | 0.989 |
| bootstrap_est_filtrado | 2.1500 | 0.979 | 0.941 | 0.981 | 0.996 |
| caminata_aleatoria | 2.1664 | 0.987 | 0.928 | 0.956 | 0.978 |
| sim_hist_pond | 2.1957 | 1.000 | 0.856 | 0.906 | 0.942 |
| lightgbm_cuantiles | 2.2133 | 1.008 | 0.861 | 0.915 | 0.972 |

Por episodio:

| modelo | CRPS normal | cob95 normal | CRPS covid_2020 | cob95 covid_2020 | CRPS estres_2022 | cob95 estres_2022 |
|---|---|---|---|---|---|---|
| bootstrap_est | 1.9246 | 0.974 | 4.6348 | 0.593 | 2.7260 | 0.906 |
| bootstrap_est_filtrado | 1.9456 | 0.989 | 4.1996 | 0.930 | 2.8412 | 0.935 |
| caminata_aleatoria | 1.9632 | 0.980 | 4.4711 | 0.663 | 2.6874 | 0.906 |
| ewma_0.94 | 1.9285 | 0.965 | 4.2848 | 0.837 | 2.8192 | 0.914 |
| gjr_t | 1.9284 | 0.971 | 4.3433 | 0.919 | 2.7546 | 0.914 |
| lightgbm_cuantiles | 1.9866 | 0.926 | 4.7492 | 0.686 | 2.8163 | 0.957 |
| sim_hist_pond | 1.9956 | 0.932 | 4.6712 | 0.558 | 2.5823 | 0.863 |

n por grupo: normal = 1332, covid_2020 = 86, estres_2022 = 139

### BRL, h = 63

| modelo | CRPS | CRPS/sim_hist_pond | cob90 | cob95 | cob98 |
|---|---|---|---|---|---|
| bootstrap_est | 3.6858 | 0.920 | 0.913 | 0.951 | 0.988 |
| caminata_aleatoria | 3.6969 | 0.923 | 0.934 | 0.963 | 0.988 |
| ewma_0.94 | 3.7174 | 0.928 | 0.921 | 0.954 | 0.970 |
| bootstrap_est_filtrado | 3.7195 | 0.929 | 0.956 | 0.980 | 0.992 |
| gjr_t | 3.7243 | 0.930 | 0.920 | 0.965 | 0.994 |
| lightgbm_cuantiles | 3.9394 | 0.984 | 0.851 | 0.911 | 0.953 |
| sim_hist_pond | 4.0044 | 1.000 | 0.815 | 0.854 | 0.907 |

Por episodio:

| modelo | CRPS normal | cob95 normal | CRPS covid_2020 | cob95 covid_2020 | CRPS estres_2022 | cob95 estres_2022 |
|---|---|---|---|---|---|---|
| bootstrap_est | 3.5739 | 0.955 | 4.7010 | 0.907 | 4.1302 | 0.935 |
| bootstrap_est_filtrado | 3.5823 | 0.978 | 4.6587 | 1.000 | 4.4531 | 0.986 |
| caminata_aleatoria | 3.5933 | 0.966 | 4.6115 | 0.942 | 4.1232 | 0.942 |
| ewma_0.94 | 3.5666 | 0.956 | 4.9724 | 0.895 | 4.3855 | 0.978 |
| gjr_t | 3.5920 | 0.963 | 4.9914 | 0.977 | 4.2080 | 0.978 |
| lightgbm_cuantiles | 3.7691 | 0.910 | 5.4922 | 0.826 | 4.6111 | 0.978 |
| sim_hist_pond | 4.0372 | 0.857 | 4.4226 | 0.686 | 3.4309 | 0.935 |

n por grupo: normal = 1332, covid_2020 = 86, estres_2022 = 139

### BRL: VaR al 95 % y 99 % en ambas colas, h = 1 (Kupiec y Christoffersen)

Cola inf = caída de la divisa frente al peso; sup = alza.

| modelo | cola | tasa | p_uc | p_ind | p_cc |
|---|---|---|---|---|---|
| bootstrap_est | inf 1 % | 0.0058 | 0.069 | 0.746 | 0.182 |
| bootstrap_est | inf 5 % | 0.0546 | 0.412 | 0.131 | 0.228 |
| bootstrap_est | sup 5 % | 0.0604 | 0.069 | <0,001 | <0,001 |
| bootstrap_est | sup 1 % | 0.0083 | 0.500 | 0.095 | 0.198 |
| bootstrap_est_filtrado | inf 1 % | 0.0064 | 0.129 | 0.719 | 0.296 |
| bootstrap_est_filtrado | inf 5 % | 0.0475 | 0.652 | 0.358 | 0.592 |
| bootstrap_est_filtrado | sup 5 % | 0.0552 | 0.351 | 0.008 | 0.020 |
| bootstrap_est_filtrado | sup 1 % | 0.0116 | 0.546 | 0.016 | 0.045 |
| caminata_aleatoria | inf 1 % | 0.0103 | 0.913 | 0.564 | 0.842 |
| caminata_aleatoria | inf 5 % | 0.0430 | 0.197 | 0.234 | 0.214 |
| caminata_aleatoria | sup 5 % | 0.0430 | 0.197 | <0,001 | <0,001 |
| caminata_aleatoria | sup 1 % | 0.0148 | 0.077 | 0.349 | 0.135 |
| ewma_0.94 | inf 1 % | 0.0161 | 0.027 | 0.366 | 0.058 |
| ewma_0.94 | inf 5 % | 0.0495 | 0.921 | 0.651 | 0.898 |
| ewma_0.94 | sup 5 % | 0.0533 | 0.553 | 0.005 | 0.015 |
| ewma_0.94 | sup 1 % | 0.0154 | 0.047 | 0.005 | 0.003 |
| gjr_t | inf 1 % | 0.0116 | 0.546 | 0.516 | 0.675 |
| gjr_t | inf 5 % | 0.0527 | 0.632 | 0.045 | 0.120 |
| gjr_t | sup 5 % | 0.0559 | 0.296 | 0.028 | 0.052 |
| gjr_t | sup 1 % | 0.0116 | 0.546 | 0.016 | 0.045 |
| lightgbm_cuantiles | inf 1 % | 0.0141 | 0.123 | 0.427 | 0.222 |
| lightgbm_cuantiles | inf 5 % | 0.0591 | 0.109 | 0.076 | 0.057 |
| lightgbm_cuantiles | sup 5 % | 0.0552 | 0.351 | 0.905 | 0.643 |
| lightgbm_cuantiles | sup 1 % | 0.0135 | 0.189 | 0.031 | 0.041 |
| sim_hist_pond | inf 1 % | 0.0109 | 0.720 | 0.540 | 0.777 |
| sim_hist_pond | inf 5 % | 0.0533 | 0.553 | 0.041 | 0.104 |
| sim_hist_pond | sup 5 % | 0.0520 | 0.716 | 0.003 | 0.012 |
| sim_hist_pond | sup 1 % | 0.0122 | 0.398 | 0.020 | 0.046 |

### Model Confidence Set (α = 0,10)

Conjunto de modelos que, con 90 % de confianza, contiene al de menor CRPS esperado (Hansen, Lunde y Nason). Compara TODOS los modelos a la vez, líneas base incluidas, así que no premia al ganador de muchas pruebas por pares. Bootstrap estacionario, 5000 réplicas, bloque máx(2h, 10), estadístico de rango, semilla fija. p_mcs ≥ 0,10 ⇒ el modelo queda en el conjunto.

### h = 1

| modelo | CRPS | p_mcs | en el MCS |
|---|---|---|---|
| lightgbm_cuantiles | 0.5093 | 1.000 | **sí** |
| bootstrap_est_filtrado | 0.5096 | 0.963 | **sí** |
| ewma_0.94 | 0.5097 | 0.963 | **sí** |
| gjr_t | 0.5109 | 0.115 | **sí** |
| sim_hist_pond | 0.5138 | 0.115 | **sí** |
| caminata_aleatoria | 0.5151 | 0.040 | no |
| bootstrap_est | 0.5176 | 0.012 | no |

Conjunto superior en h=1 (5 de 7, n = 1557, bloque 10): `lightgbm_cuantiles`, `bootstrap_est_filtrado`, `ewma_0.94`, `gjr_t`, `sim_hist_pond`.

### h = 5

| modelo | CRPS | p_mcs | en el MCS |
|---|---|---|---|
| ewma_0.94 | 1.1155 | 1.000 | **sí** |
| bootstrap_est_filtrado | 1.1159 | 0.847 | **sí** |
| gjr_t | 1.1167 | 0.847 | **sí** |
| lightgbm_cuantiles | 1.1256 | 0.710 | **sí** |
| sim_hist_pond | 1.1261 | 0.585 | **sí** |
| bootstrap_est | 1.1276 | 0.500 | **sí** |
| caminata_aleatoria | 1.1301 | 0.167 | **sí** |

Conjunto superior en h=5 (7 de 7, n = 1557, bloque 10): `ewma_0.94`, `bootstrap_est_filtrado`, `gjr_t`, `lightgbm_cuantiles`, `sim_hist_pond`, `bootstrap_est`, `caminata_aleatoria`.

### h = 21

| modelo | CRPS | p_mcs | en el MCS |
|---|---|---|---|
| gjr_t | 2.1356 | 1.000 | **sí** |
| ewma_0.94 | 2.1382 | 0.848 | **sí** |
| bootstrap_est | 2.1459 | 0.848 | **sí** |
| bootstrap_est_filtrado | 2.1500 | 0.659 | **sí** |
| caminata_aleatoria | 2.1664 | 0.591 | **sí** |
| sim_hist_pond | 2.1957 | 0.654 | **sí** |
| lightgbm_cuantiles | 2.2133 | 0.659 | **sí** |

Conjunto superior en h=21 (7 de 7, n = 1557, bloque 42): `gjr_t`, `ewma_0.94`, `bootstrap_est`, `bootstrap_est_filtrado`, `caminata_aleatoria`, `sim_hist_pond`, `lightgbm_cuantiles`.

### h = 63

| modelo | CRPS | p_mcs | en el MCS |
|---|---|---|---|
| bootstrap_est | 3.6858 | 1.000 | **sí** |
| caminata_aleatoria | 3.6969 | 0.940 | **sí** |
| ewma_0.94 | 3.7174 | 0.940 | **sí** |
| bootstrap_est_filtrado | 3.7195 | 0.940 | **sí** |
| gjr_t | 3.7243 | 0.892 | **sí** |
| lightgbm_cuantiles | 3.9394 | 0.892 | **sí** |
| sim_hist_pond | 4.0044 | 0.676 | **sí** |

Conjunto superior en h=63 (7 de 7, n = 1557, bloque 126): `bootstrap_est`, `caminata_aleatoria`, `ewma_0.94`, `bootstrap_est_filtrado`, `gjr_t`, `lightgbm_cuantiles`, `sim_hist_pond`.

### Semáforo de Basilea (VaR al 99 %, h = 1)

Excepciones en ventanas móviles de 250 observaciones: verde 0-4, amarillo 5-9, rojo 10 o más (esperadas 2,5). Porcentaje de ventanas en cada zona. Cola inferior = caída del dólar; superior = alza.

| modelo | cola | verde | amarillo | rojo | máx. excepciones | media por ventana |
|---|---|---|---|---|---|---|
| bootstrap_est | inferior | 100.0 % | 0.0 % | 0.0 % | 4 | 1.19 |
| bootstrap_est | superior | 82.3 % | 17.7 % | 0.0 % | 6 | 2.06 |
| bootstrap_est_filtrado | inferior | 100.0 % | 0.0 % | 0.0 % | 3 | 1.38 |
| bootstrap_est_filtrado | superior | 95.7 % | 4.3 % | 0.0 % | 5 | 2.49 |
| caminata_aleatoria | inferior | 80.4 % | 19.6 % | 0.0 % | 6 | 2.28 |
| caminata_aleatoria | superior | 63.9 % | 36.1 % | 0.0 % | 9 | 3.56 |
| ewma_0.94 | inferior | 67.3 % | 32.7 % | 0.0 % | 8 | 3.96 |
| ewma_0.94 | superior | 83.0 % | 17.0 % | 0.0 % | 7 | 3.64 |
| gjr_t | inferior | 95.8 % | 4.2 % | 0.0 % | 5 | 2.75 |
| gjr_t | superior | 89.6 % | 10.4 % | 0.0 % | 6 | 2.79 |
| lightgbm_cuantiles | inferior | 67.7 % | 32.3 % | 0.0 % | 7 | 3.44 |
| lightgbm_cuantiles | superior | 79.7 % | 20.3 % | 0.0 % | 6 | 3.12 |
| sim_hist_pond | inferior | 96.2 % | 3.8 % | 0.0 % | 6 | 2.09 |
| sim_hist_pond | superior | 79.6 % | 20.4 % | 0.0 % | 8 | 2.50 |

### Expected Shortfall al 97,5 % y prueba Z2 de Acerbi-Székely (h = 1)

ES = promedio de la cola de probabilidad 2,5 % de cada pronóstico (rejilla de 25 cuantiles pedida en la misma corrida). Z2 = 1 − Σ y·I/(T·α·ES): vale 0 si VaR y ES son correctos y es negativo si el riesgo de cola está subestimado. «exceso» = promedio de y/ES en los días de violación (1 = el ES acierta la magnitud). Umbral de referencia del artículo: Z2 < −0,70 rechaza al 5 %. No hay p-valor exacto (no se guardan las simulaciones completas).

| modelo | cola | violaciones | esperadas | exceso | Z2 | al 5 % |
|---|---|---|---|---|---|---|
| bootstrap_est | inferior | 31 | 38.9 | 0.886 | 0.294 | no rechaza |
| bootstrap_est | superior | 47 | 38.9 | 0.867 | -0.047 | no rechaza |
| bootstrap_est_filtrado | inferior | 36 | 38.9 | 0.942 | 0.129 | no rechaza |
| bootstrap_est_filtrado | superior | 43 | 38.9 | 0.966 | -0.067 | no rechaza |
| caminata_aleatoria | inferior | 33 | 38.9 | 1.097 | 0.070 | no rechaza |
| caminata_aleatoria | superior | 40 | 38.9 | 1.090 | -0.120 | no rechaza |
| ewma_0.94 | inferior | 47 | 38.9 | 1.078 | -0.302 | no rechaza |
| ewma_0.94 | superior | 47 | 38.9 | 1.089 | -0.315 | no rechaza |
| gjr_t | inferior | 49 | 38.9 | 0.971 | -0.222 | no rechaza |
| gjr_t | superior | 50 | 38.9 | 0.974 | -0.251 | no rechaza |
| sim_hist_pond | inferior | 43 | 38.9 | 1.019 | -0.126 | no rechaza |
| sim_hist_pond | superior | 38 | 38.9 | 1.043 | -0.018 | no rechaza |

ES «no aplica»:
- `lightgbm_cuantiles`: no aplica: entrena un modelo por nivel solo para los 11 niveles del protocolo; un cuantil del 0,25 % se apoyaría en muy pocas observaciones por nivel.

### Uniformidad del PIT

Ji-cuadrado sobre las 12 casillas que definen los 11 cuantiles (si el pronóstico está calibrado, cada casilla recibe su probabilidad nominal). A h = 1 es exacta; a h > 1 las observaciones se traslapan: se usa n efectivo = n/h, se fusionan casillas extremas con menos de 5 esperadas y el p-valor es **aproximado**. p < 0,05 rechaza la calibración.

| modelo | p (h=1) | p (h=5), aprox. | p (h=21), aprox. | p (h=63), aprox. |
|---|---|---|---|---|
| bootstrap_est | <0,001 | 0.244 | 0.968 | 0.799 |
| bootstrap_est_filtrado | 0.353 | 0.621 | 0.475 | 0.653 |
| caminata_aleatoria | 0.009 | 0.069 | 0.450 | 0.711 |
| ewma_0.94 | 0.121 | 0.827 | 0.864 | 0.810 |
| gjr_t | 0.096 | 0.686 | 0.934 | 0.620 |
| lightgbm_cuantiles | 0.019 | 0.393 | 0.752 | 0.635 |
| sim_hist_pond | 0.929 | 0.987 | 0.954 | 0.839 |

![PIT por casillas](figs/prueba_multidivisa_BRL_pit.png)

Figura: frecuencia observada sobre nominal por casilla, para el modelo de menor CRPS en cada horizonte. 1 = calibrado; barras extremas > 1 = colas subcubiertas.

### Acierto direccional (h = 1, diagnóstico)

Signo de la mediana pronosticada contra el signo del rendimiento observado (se descartan los ceros). Binomial: H0 acierto = 50 %. Pesaran-Timmermann (PT): descuenta el acierto que se logra por predecir siempre el signo más frecuente. Se reporta, no se optimiza. En los modelos de media cero que simulan, la mediana es ruido de simulación: su acierto ronda el 50 % por construcción. «no aplica» = mediana siempre cero o de un solo signo.

| modelo | acierto | n | p binomial | PT S | p PT |
|---|---|---|---|---|---|
| bootstrap_est | 52.3 % | 1533 | 0.082 | 1.74 | 0.041 |
| bootstrap_est_filtrado | 52.3 % | 1533 | 0.082 | 1.74 | 0.041 |
| caminata_aleatoria | no aplica | 0 | — | — | — |
| ewma_0.94 | no aplica | 0 | — | — | — |
| gjr_t | 47.8 % | 1557 | 0.094 | -1.69 | 0.954 |
| lightgbm_cuantiles | 51.6 % | 1557 | 0.224 | 1.31 | 0.094 |
| sim_hist_pond | 51.1 % | 1557 | 0.389 | 0.10 | 0.460 |

### Horizontes largos (h = 126 y 252): cobertura con n efectivo

Corrida aparte (runs/backtest_largo/). Los orígenes diarios se traslapan casi por completo: la evidencia equivale a n/h ventanas independientes. Se reporta la cobertura observada y el intervalo binomial exacto del 95 % con n efectivo. Es **descriptivo**: «compatible» solo dice que el nominal cae en un intervalo muy ancho. Sin MCS ni Diebold-Mariano a estos horizontes (N1).

| modelo | h | intervalo | cobertura | n | n efectivo | IC 95 % (n ef.) | compatible | CRPS (descr.) |
|---|---|---|---|---|---|---|---|---|
| bootstrap_est | 126 | 90 % | 0.948 | 1368 | 11 | 0.59 – 1.00 | sí | 4.772 |
| bootstrap_est | 126 | 95 % | 0.990 | 1368 | 11 | 0.72 – 1.00 | sí | 4.772 |
| bootstrap_est | 252 | 90 % | 0.914 | 1368 | 5 | 0.48 – 1.00 | sí | 7.615 |
| bootstrap_est | 252 | 95 % | 0.951 | 1368 | 5 | 0.48 – 1.00 | sí | 7.615 |
| bootstrap_est_filtrado | 126 | 90 % | 0.995 | 1368 | 11 | 0.72 – 1.00 | sí | 4.888 |
| bootstrap_est_filtrado | 126 | 95 % | 1.000 | 1368 | 11 | 0.72 – 1.00 | sí | 4.888 |
| bootstrap_est_filtrado | 252 | 90 % | 0.979 | 1368 | 5 | 0.48 – 1.00 | sí | 7.680 |
| bootstrap_est_filtrado | 252 | 95 % | 0.996 | 1368 | 5 | 0.48 – 1.00 | sí | 7.680 |
| caminata_aleatoria | 126 | 90 % | 0.992 | 1368 | 11 | 0.72 – 1.00 | sí | 4.766 |
| caminata_aleatoria | 126 | 95 % | 0.999 | 1368 | 11 | 0.72 – 1.00 | sí | 4.766 |
| caminata_aleatoria | 252 | 90 % | 0.965 | 1368 | 5 | 0.48 – 1.00 | sí | 7.467 |
| caminata_aleatoria | 252 | 95 % | 0.990 | 1368 | 5 | 0.48 – 1.00 | sí | 7.467 |
| ewma_0.94 | 126 | 90 % | 0.957 | 1368 | 11 | 0.72 – 1.00 | sí | 4.761 |
| ewma_0.94 | 126 | 95 % | 0.982 | 1368 | 11 | 0.72 – 1.00 | sí | 4.761 |
| ewma_0.94 | 252 | 90 % | 0.879 | 1368 | 5 | 0.28 – 0.99 | sí | 7.637 |
| ewma_0.94 | 252 | 95 % | 0.948 | 1368 | 5 | 0.48 – 1.00 | sí | 7.637 |
| gjr_t | 126 | 90 % | 0.970 | 1368 | 11 | 0.72 – 1.00 | sí | 4.763 |
| gjr_t | 126 | 95 % | 0.996 | 1368 | 11 | 0.72 – 1.00 | sí | 4.763 |
| gjr_t | 252 | 90 % | 0.926 | 1368 | 5 | 0.48 – 1.00 | sí | 7.598 |
| gjr_t | 252 | 95 % | 0.993 | 1368 | 5 | 0.48 – 1.00 | sí | 7.598 |
| sim_hist_pond | 126 | 90 % | 0.792 | 1368 | 11 | 0.48 – 0.98 | sí | 5.908 |
| sim_hist_pond | 126 | 95 % | 0.866 | 1368 | 11 | 0.59 – 1.00 | sí | 5.908 |
| sim_hist_pond | 252 | 90 % | 0.593 | 1368 | 5 | 0.15 – 0.95 | sí | 12.523 |
| sim_hist_pond | 252 | 95 % | 0.759 | 1368 | 5 | 0.28 – 0.99 | sí | 12.523 |

## Reproducir

```
PYTHONPATH=src python -m laboratorio.backtest multidivisa --verificar
```

La corrida no se repite: `runs/prueba_multidivisa/HECHO.json` lo impide mientras exista y guarda el SHA-256 de cada archivo de resultados; `INICIADA.json` guarda cuándo se abrió y cada reanudación.

No es asesoría financiera; los rangos describen incertidumbre estadística, no promesas.
