# Scenario Lab (Laboratorio de Escenarios)

[Español](README.md) · **English** · In the [portfolio](https://johangb.github.io/en/) it appears as **Vektor FX**.

[![The story of the project: what it is, how it works and where it got to](docs/historia.en.png)](https://johangb.github.io/en/projects/vektor-fx.html)

**[Open the page](https://johangb.github.io/demo/vektor-fx.html)** (in Spanish): each currency's range, the strategy comparison and the evidence traffic light.

A portfolio project that uses the TRM (Colombian pesos per US dollar, the official daily rate)
to answer a practical question:
**what range of outcomes is reasonable to expect, and how reliable is that range?**
The use case is "buying dollars": buying everything today versus buying in instalments.

> **Not financial advice.** The ranges describe statistical uncertainty; they are not forecasts
> or recommendations. The target amount, number of purchases and margin used in the case are
> illustrative values chosen by the author.
>
> The code, reports and documentation are written in Spanish; this page is an English summary.
> If the two ever differ, the Spanish [README.md](README.md) is the reference.

## The result, unvarnished

The project was designed to be able to say "no" honestly. Seventeen models of the daily and
cumulative change of the TRM were tried (baselines, GARCH/GJR/EGARCH, Markov switching, quantile
regression, LightGBM, block bootstrap) with a rolling origin and no information leakage. Then a
preregistered final test (2020-2026) was run **exactly once**.

| Horizon | Preregistered hypothesis | Result |
|---|---|---|
| 1 day | Quantile LightGBM beats the baseline (CRPS/base 0.977; Holm p < 0.001) | **Confirmed**, small improvement (≈ 2 %) |
| 5, 21 and 63 days | EWMA 0.94 beats its baseline | **Not confirmed** (Holm p 0.493) |
| 126 and 252 days | — | Descriptive only: 11 and 5 independent windows fit |

- Only at one day is there a useful model, and its tails are too short: it works as a central
  forecast, not as a measure of extreme risk.
- At long horizons **no model beats a simple baseline**, and the engine's ranges can be narrow:
  in development the 95 % coverage was 0.90 and 0.88; in the final test it was 0.992 and 0.932,
  but with only 11 and 5 independent windows that figure supports no conclusion. Both are published.
- The final-test data are not "never seen": the exploratory analysis and the case had shown them
  before the preregistration. The report says so.

### The figure that needs the most care

The probability that buying in instalments exceeds the budget is **25.5 %** (historical
windows), **31.5 %** (engine resampling only the free-float period) or **45.4 %** (preregistered
engine). They differ mainly in the drift each method assumes: the preregistered engine carries,
amplified about 2.1 times, the depreciation of the exchange-rate band years (1991-1999, 23 % of
the data). **None of them has out-of-sample support**, and the report shows them together. The
finding was published instead of hidden.

## How the project guarantees it did not cheat

- **Preregistration locked by hash** (`docs/prerregistro.md`, git tags `prerregistro-final` and
  `prerregistro-adenda-1`): models, hypotheses and metrics fixed before opening the test data.
  The final-test command refuses to run if the code, the environment or the data change.
- **Single run** (`INICIADA.json` and `HECHO.json` with the SHA-256 of each result). A run aborted
  by a program bug was documented as an addendum and its partial results were never opened
  (`docs/decisiones.md`).
- **Every figure in the case** ends in a `#hash` that points to its source, and states which
  out-of-sample evaluation supports it, or "no out-of-sample support".
- **Independent audit** of the final test (`docs/auditoria_independiente.md`): its findings were
  fixed or covered by tests (`tests/test_auditoria_h1.py`).
- More than 400 automated tests (`pytest`), including information-leakage tests; GitHub's
  continuous integration runs all of them except the two marked as slow (the exact number is in
  the Spanish README, where a test keeps it up to date).

## Beyond the dollar: Vektor FX

The lab is being extended into **Vektor FX**, a multi-currency version (EUR, MXN, JPY, CNY, CHF
and BRL against the Colombian peso) in phases M0-M7. Done so far: repository hygiene (M0),
multi-currency data with no gap-filling (M1), a joint simulation engine with exact triangulation
(M2) and a second preregistered test (M3), run **exactly once** on 9 December 2026.

- One day ahead, quantile LightGBM beat its baseline in **5 of 6 currencies** (EUR, JPY, CNY, CHF
  and BRL; CRPS/base 0.979-0.991). MXN was **not confirmed** (Holm p 0.088).
- The improvements are small (0.9-2.1 %), and four of the five Holm p-values are 0.045, just under
  the threshold. It is nearly the opposite of what was written down before opening the data
  (success was expected in MXN and BRL), and it is published as it came out.
- The 2020-2026 period was declared "partially seen", because half of every cross rate is the TRM,
  which had already been seen.
- Since 15 December 2026, forecasts are **sealed** weekly in `pronosticos/` and never edited. The
  first formal evaluation needs at least 40 seals whose 63-day horizon has passed.

- An **evidence traffic light** (M4) is computed from both tests for each currency and horizon. The
  program refuses to show a central forecast unless its hypothesis passed: 6 cells out of 42, all
  one day ahead. Everywhere else it only gives the range.

Details (in Spanish): [preregistration](docs/prerregistro_multidivisa.md) ·
[report](reports/prueba_multidivisa.md) · [traffic light](reports/evidencia.md).

## Running it (Windows, PowerShell)

```powershell
pip install -e ".[dev]"
pytest -q
$env:PYTHONPATH = "src"
python -m laboratorio.motor compra_dolares --trayectorias 10000 --semilla 20240501
python -m laboratorio.motor pagos_multidivisa
```

**Reproducing the final test.** Hash verification (`python -m laboratorio.backtest final
--verificar`) only passes with the code and environment exactly as they were when it ran. Do it
in a clean checkout of the tag (`git checkout prerregistro-adenda-1`), with Python 3.11.9 and the
exact versions in [`requirements-prueba-final.txt`](requirements-prueba-final.txt):
`pip install -e ".[dev]" -c requirements-prueba-final.txt`. On the current branch it fails on
purpose, because the case engine changed after the test (see `docs/decisiones.md`).

**Reproducing a case run.** Each record (`runs/<id>/ficha.json`) is reproduced in a clean
checkout of the tag `corrida-<id>`, the commit whose code has the record's `hash_codigo`: there,
`python -m laboratorio.motor reproducir` prints "COINCIDE" (matches). On the current branch it
prints "NO REPRODUCIBLE" on purpose, because the code changed. Table, steps and tests in
[`docs/reproduccion.md`](docs/reproduccion.md).

If `data/processed` is missing, the tests rebuild it from `data/raw` (versioned) at start-up with
`python -m laboratorio.datos.limpieza`; no test is skipped for lack of data. The final-test
results (`runs/prueba_final*/`, `.csv.gz` files) are not in git because of their size; see
`docs/decisiones.md` to verify their SHA-256.

## Structure

```
data/raw/            original data, immutable
data/processed/      regenerated from raw
data/respaldo/       final-test summary, with hash
docs/                preregistration, decisions, assumptions, AI use, status
docs/prompts/        working instructions given to the AI, by version
reports/             phase 0 (exploration), phase 2 (development), final test, case
src/laboratorio/     data · models · backtest · engine · reports
tests/
```

Key documents (in Spanish): [preregistration](docs/prerregistro.md) ·
[decisions](docs/decisiones.md) · [assumptions](docs/supuestos.md) · [AI use](docs/uso_de_ia.md) ·
[independent audit](docs/auditoria_independiente.md) ·
[final-test report](reports/prueba_final.md) · [buying-dollars case](reports/compra_dolares.md) · [multi-currency payments case](reports/pagos_multidivisa.md)

## Limitations

- A single series (the TRM) and a single 27-year free-float regime: few stress episodes.
- At 63 days or more there are very few independent windows; almost any coverage is "compatible".
- External variables and interest rates enter with a lag; their revisions are not modelled.
- A personal portfolio project, not endorsed by any financial institution.

## License

- **Code** (`src/`, `tests/` and configuration files such as `pyproject.toml`,
  `requirements-prueba-final.txt` and `.github/`): [MIT](LICENSE).
- **Reports, documentation and figures** (`reports/`, including its figures, and `docs/`):
  [CC BY 4.0](LICENSE-docs).
- **Project results and assumptions** (`runs/`, `data/respaldo/` and `data/supuestos/`):
  [CC BY 4.0](LICENSE-docs), like the reports. `runs/` and `data/respaldo/` are computed from the
  public data below; the license covers what the project contributes, and the source figures
  remain subject to their sources' terms.
- **Data in `data/raw/`**: neither license applies. They keep their sources' terms (Colombia's
  Financial Superintendence, Banco de la República, DANE and FRED of the Federal Reserve Bank of
  St. Louis); check each source before reusing them. The same holds for `data/processed/`, which
  is derived from them.
