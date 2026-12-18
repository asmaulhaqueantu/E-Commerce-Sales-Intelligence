# Data validation, result reconciliation and limitations

## Completed audit (existing data and saved outputs)

| Check | Finding |
|---|---|
| Order table size | 8,019 records, 17 columns |
| Duplicate order IDs | 0 |
| Missing values | 0 across all 17 columns in the audited upload |
| Synthetic flag | 8,019 / 8,019 true |
| Four statuses | Delivered 4,660; Cancelled 1,115; Returned 1,137; Processing 1,107 |
| Full-period revenue | BDT 9,410,082.23 delivered-only |
| Complete-month revenue | BDT 9,398,274.34 in saved monthly aggregate |
| Partial October 2023 | BDT 11,807.89 excluded from complete-month aggregate |
| Meta period | 11 Apr – 30 Nov 2026 (CSV reporting fields, not its filename) |
| Meta file structure | 20 rows incl. one unnamed total; named rows only summed |
| Campaign normalization | Case, whitespace and one configured name alias; not attribution |
| Existing report | Five page definitions, 50 visual definitions; not live rendered or refreshed here |

## Reconcile the three sales figures

These totals use different scopes, not conflicting arithmetic.

| Value | Scope and source |
|---|---|
| 9.41M | Full delivered-order file (30 Oct 2023–30 Nov 2026); existing `results/rozen/overview.csv` |
| 9.40M | Sum of 37 complete months (Nov 2023–Nov 2026), `results/rozen/actual_monthly.csv`; matches reported executive rounded value. DAX not evaluated. |
| 2.65M | BDT 2,650,409.28 total delivered revenue filtered to original Meta reporting window, reproduced in earlier audit and saved aligned marketing summary. Not necessarily paid revenue. |

The legacy full-history paid ROAS of 168.64x has been reproduced; the existing separate reporting-period-aligned export shows 46.18x. Both are cross-source methodology demonstrations. Alignment does not correct synthetic attribution, and the aligned output uses first observed customers within the supplied filtered set rather than proving true first acquisition. Neither ratio establishes real ad effectiveness. Do not mix the older dashboard's values with the reporting-period export or claim a synchronized report. Actual purchase counts are independent Meta results, not the count of simulated orders.

Original private exports and campaign-level results are intentionally not included. The numeric marketing examples are derived audit results, not claims about realized performance. Review permission before publicly disclosing them; the interview guide records the underlying private aggregate calculations for personal preparation.

## Forecast snapshot reconciliation

| Snapshot | WAPE | Next six-month forecast | Caveat |
|---|---:|---:|---|
| Legacy dashboard, previously reported display | 11.71% | Approx. BDT 2.69M | Unchanged PBIX; metric definitions and filter context not evaluated |
| Saved updated Python case-study results | 11.08% | BDT 2,720,929.84 | Damped Holt-Winters, mean rolling-origin WAPE, 37 months |
| Retrospective holdout | 9.68% | Not a future forecast total | Jun–Nov 2026, MAE 31,814.75 BDT, RMSE 35,999.47 BDT |

Do not attribute the version difference to one exact code change without version lineage. In the archived winning model output the 95% bounds are empty; existing dashboard visuals mentioning intervals cannot be treated as validated uncertainty estimates.

## Risk register

| Limitation | Consequence | Future improvement (optional) |
|---|---|---|
| Synthetic orders and unverified campaign labels | Cannot infer actual revenue, demand, retention or ROI | Permissioned, reconciled order-level records |
| Unequal dates and aggregated Meta spend | Inflated/unstable marketing ratios | Align dates, attribution window and campaign IDs; include actual conversion value |
| Static 122 FX assumption | Approximate BDT spend | Date-specific rates with source |
| Missing spend/results coerced to zero | Can understate spend or purchase counts | Explicit validity checks, missingness monitoring |
| First observed delivered order proxy | Not necessarily first true acquisition | Customer history before analysis start, deduplicated customer IDs |
| Limited monthly observations and overlapping backtests | Uncertain external performance | More history, prospective holdout and rolling monitoring |
| No exogenous regressors or costs | Forecast misses interventions; revenue is not margin | Promotion, inventory, seasonality, cost and fulfillment data |
| No uncertainty validation for winner | No reliable prediction range | Backtest interval coverage before presenting intervals |
| Rule-based RFM score ties and thresholds | Segments are sensitive to snapshot and rules | Stability checks, controlled experiments |
| Dashboard not refreshed or filter evaluated here | Legacy cards may differ from saved Python result | Approved future Desktop QA; no change needed for current portfolio documentation |
| Public release rights not audited | Data and embedded-report exposure risk | Review source labels, permissions and screenshot details |

## Evidence and verification boundaries

- Source formulas were inspected in the existing Python modules.
- Earlier audit independently recalculated order and advertising metrics from uploaded inputs.
- This packaging release inspected saved results and report bindings and preserved original Python, notebook, data, tests, and output files byte-for-byte from the existing public package. No new forecasting run, resampling of source data, or Power BI changes were requested or performed.
- The repository has an existing test suite and CI workflow; no claim is made that tests passed in this packaging environment. The archived artifacts are historical evidence, not new execution results.
