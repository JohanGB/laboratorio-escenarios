# M3 · Desarrollo multidivisa (solo datos anteriores a 2020-01-01)

No es asesoría financiera; los rangos describen incertidumbre estadística, no promesas.

Backtest de origen móvil de los siete modelos del catálogo cerrado sobre X/COP, con el protocolo de la TRM (`backtest/particion.py`): orígenes desde 2005-01-03 (CNY: desde 2005-07-22), reajuste 21 (LightGBM 63), embargo 63, ventana expansiva. Ningún dato desde 2020-01-01 se cargó (`cargar_desarrollo_divisa`, con prueba).

**Estas cifras no cambian las hipótesis**: se fijaron antes de calcularlas (prerregistro multidivisa, sección 5 y pregunta 9).

## Comparación de las hipótesis en desarrollo (h = 1)

| divisa | CRPS lightgbm/base | t (HLN) | p | p (Holm, 6) | n | en desarrollo |
|---|---|---|---|---|---|---|
| EUR | 0.995 | -1.56 | 0.059 | 0.059 | 3483 | sin evidencia |
| MXN | 0.988 | -3.29 | <0,001 | 0.002 | 3483 | mejor |
| JPY | 0.986 | -4.10 | <0,001 | <0,001 | 3483 | mejor |
| CNY | 0.970 | -5.88 | <0,001 | <0,001 | 3351 | mejor |
| CHF | 0.992 | -2.30 | 0.011 | 0.021 | 3483 | mejor |
| BRL | 0.984 | -3.78 | <0,001 | <0,001 | 3483 | mejor |

## CRPS relativo a `sim_hist_pond`, h = 1

| divisa | caminata_aleatoria | sim_hist_pond | ewma_0.94 | bootstrap_est | bootstrap_est_filtrado | gjr_t | lightgbm_cuantiles |
|---|---|---|---|---|---|---|---|
| EUR | 1.015 | 1.000 | 0.989 | 1.011 | 0.989 | 0.988 | 0.995 |
| MXN | 1.093 | 1.000 | 0.992 | 1.009 | 0.991 | 0.990 | 0.988 |
| JPY | 1.017 | 1.000 | 0.986 | 1.018 | 0.986 | 0.985 | 0.986 |
| CNY | 1.043 | 1.000 | 0.981 | 1.047 | 0.982 | 0.986 | 0.970 |
| CHF | 1.014 | 1.000 | 0.992 | 1.009 | 0.992 | 0.988 | 0.992 |
| BRL | 1.023 | 1.000 | 0.985 | 1.011 | 0.984 | 0.983 | 0.984 |

## CRPS relativo a `sim_hist_pond`, h = 5

| divisa | caminata_aleatoria | sim_hist_pond | ewma_0.94 | bootstrap_est | bootstrap_est_filtrado | gjr_t | lightgbm_cuantiles |
|---|---|---|---|---|---|---|---|
| EUR | 1.002 | 1.000 | 0.988 | 1.004 | 0.991 | 0.986 | 1.019 |
| MXN | 1.057 | 1.000 | 0.986 | 1.002 | 0.986 | 0.989 | 1.007 |
| JPY | 1.008 | 1.000 | 0.987 | 1.012 | 0.989 | 0.985 | 1.007 |
| CNY | 1.018 | 1.000 | 0.985 | 1.034 | 0.990 | 1.000 | 1.000 |
| CHF | 0.999 | 1.000 | 0.992 | 0.999 | 0.994 | 0.987 | 1.006 |
| BRL | 1.009 | 1.000 | 0.976 | 1.001 | 0.976 | 0.979 | 0.981 |

## CRPS relativo a `sim_hist_pond`, h = 21

| divisa | caminata_aleatoria | sim_hist_pond | ewma_0.94 | bootstrap_est | bootstrap_est_filtrado | gjr_t | lightgbm_cuantiles |
|---|---|---|---|---|---|---|---|
| EUR | 0.966 | 1.000 | 0.964 | 0.975 | 0.971 | 0.959 | 1.100 |
| MXN | 1.003 | 1.000 | 0.959 | 0.974 | 0.963 | 0.967 | 1.012 |
| JPY | 0.975 | 1.000 | 0.972 | 0.981 | 0.980 | 0.966 | 1.031 |
| CNY | 0.976 | 1.000 | 0.957 | 0.996 | 0.987 | 0.992 | 1.046 |
| CHF | 0.968 | 1.000 | 0.968 | 0.972 | 0.976 | 0.962 | 1.055 |
| BRL | 0.971 | 1.000 | 0.947 | 0.961 | 0.959 | 0.948 | 0.981 |

## CRPS relativo a `sim_hist_pond`, h = 63

| divisa | caminata_aleatoria | sim_hist_pond | ewma_0.94 | bootstrap_est | bootstrap_est_filtrado | gjr_t | lightgbm_cuantiles |
|---|---|---|---|---|---|---|---|
| EUR | 0.885 | 1.000 | 0.900 | 0.916 | 0.917 | 0.881 | 1.138 |
| MXN | 0.918 | 1.000 | 0.895 | 0.894 | 0.923 | 0.882 | 0.997 |
| JPY | 0.899 | 1.000 | 0.906 | 0.917 | 0.930 | 0.895 | 1.028 |
| CNY | 0.890 | 1.000 | 0.894 | 0.916 | 0.982 | 0.913 | 1.039 |
| CHF | 0.898 | 1.000 | 0.910 | 0.915 | 0.936 | 0.896 | 1.041 |
| BRL | 0.915 | 1.000 | 0.915 | 0.910 | 0.943 | 0.902 | 1.017 |

Orígenes por divisa (h = 1): EUR 3483, MXN 3483, JPY 3483, CNY 3351, CHF 3483, BRL 3483.

Valores < 1 = menor error que la línea base. Descriptivo: sin pruebas formales salvo la tabla de h = 1, que solo anticipa qué esperar de la evaluación retrospectiva.
