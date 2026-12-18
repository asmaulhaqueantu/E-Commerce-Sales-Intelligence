# Technical methodology and KPI dictionary

## Pipeline map

| Component | Existing responsibility |
|---|---|
| `run_pipeline.py` | CLI entry point; loads delivered orders and Meta campaigns, orchestrates the three modules, writes CSVs and a forecast chart |
| `src/config.py` | Paths, fixed USD-to-BDT rate (122), model settings, purchase indicator and campaign-name mapping |
| `src/data_loader.py` | Required columns, numeric order totals, nonmissing required fields, unique IDs, nonnegative totals, exact Delivered filter, normalized campaign names |
| `src/forecasting.py` | Monthly aggregation, five model functions, expanding-window backtest, mean metrics and winner selection |
| `src/metrics.py` | MAE, RMSE, WAPE; zero actual denominator raises an error |
| `src/rfm.py` | Customer grouping, tie-preserving midrank quintile scores, deterministic rule-based segments |
| `src/meta_ads.py` | Campaign grouping/outer merge, spend conversion, illustrative ROAS and CAC, separate purchase-event summaries and unmatched-name checks |
| `scripts/holdout.py` | Chronological last-six-month retrospective evaluation after model selection on earlier history |
| `tests/` | Existing metric, normalization, RFM tie, zero purchase and backtest unit checks |

## Sales and customer metrics

All sales calculations are in BDT and use only rows where `order_status == "Delivered"`.

| Metric | Definition | Important qualification |
|---|---|---|
| Full-period delivered revenue | Sum of `order_total_bdt` | Synthetic totals include shipping as encoded; not net profit |
| Complete-month revenue | Sum of monthly aggregates beginning Nov 2023 | Excludes partial Oct 2023 |
| Delivered orders | Distinct delivered order IDs | Source validation requires unique IDs |
| Delivered customers | Distinct customer IDs in delivered subset | Synthetic IDs, not actual persons |
| AOV | Delivered revenue / delivered orders | Equal to mean order value because order IDs are unique |
| Recency | Days from snapshot (maximum delivered timestamp + one day) to last delivered timestamp | Snapshot advances with data; not wall-clock today |
| Frequency | Distinct delivered order IDs by customer | Not units purchased |
| Monetary | Sum delivered order totals by customer | Not lifetime profit |
| RFM | Midrank percentile quintiles, reversed Recency; FM = mean(F, M) | Rule-based, not unsupervised clustering or predictive classification |

## Forecasting

Aggregation uses calendar-month starts, then slices from 2023-11-01. Empty months inside the observed span become zero through resampling; missing historical months need review, and a final partial month is not automatically detected.

- Naive: repeat last observed revenue.
- MA_3m: repeat the trailing three-month mean.
- Seasonal Naive: repeat the last seasonal cycle (12 months).
- Holt-Winters Damped: additive damped trend; multiplicative seasonality if all observations are positive, additive otherwise.
- ETS Damped: additive error and damped additive trend, with analogous seasonality; model-based 95% prediction intervals only if ETS is selected.

For each rolling origin the model trains on historical data only and predicts the next six months. Origins range from the first 24 months to the last feasible six-month validation window. The code averages each metric over origins, sorts by mean WAPE, and fits the best model on all history.

```text
MAE = mean(|actual - predicted|)
RMSE = sqrt(mean((actual - predicted)^2))
WAPE (%) = 100 * sum(|actual - predicted|) / sum(|actual|)
```

WAPE is not MAPE and is not accuracy. Its denominator weights by actual revenue volume; it is undefined if the total absolute actual is zero. Mean origin WAPE differs from pooling all errors across origins. Eight overlapping windows are not eight independent experiments. The separate holdout script selects on history ending May 2026 and evaluates June–November 2026; that result is retrospective because the full dataset had already been examined.

## Advertising and attribution

Spend is grouped by normalized campaign name after removing the unnamed aggregate row. Orders are independently grouped by normalized campaign source. Campaign tables use outer joins so unmatched campaigns remain inspectable. `has_spend` means positive spend in the export; it does not establish causal attribution.

| Metric | Existing implementation |
|---|---|
| Spend (BDT) | sum of campaign USD spend × fixed 122 BDT/USD |
| Matched paid revenue | sum of synthetic delivered revenue on campaign names with positive spend |
| Campaign ROAS | matched campaign revenue / corresponding campaign spend, undefined for zero spend |
| Portfolio Paid ROAS | matched campaign revenue / **all** Meta campaign spend (including nonpurchase rows) |
| Blended ROAS | all delivered revenue / all Meta spend |
| New customers | First observed delivered order per customer (sorted by date) |
| Paid CAC | all Meta spend / first-observed customers in names with positive spend |
| Campaign CAC | campaign spend / first-observed customers for that campaign |
| Reported purchases | sum of Results only where indicator = `actions:offsite_conversion.fb_pixel_purchase` |
| Cost per reported purchase | purchase-event row spend / reported purchase count, not CAC |

Ratios of totals are not simple averages of campaign ratios. A zero denominator means undefined rather than zero. Unmatched spend/revenue is not proof of organic acquisition or campaign failure. Missing or malformed spend and Results values become zero in the existing code, a potential bias. Name normalization is not identity reconciliation; no order ID, ad ID, click ID, attribution window, currency history or validated conversion revenue links the sources. Therefore ROAS and CAC based on synthetic orders must remain explicitly illustrative.

## Output contracts

See [results/README.md](../results/README.md) for archived versus runtime outputs and [dashboard/README.md](../dashboard/README.md) for the report snapshot. No production database, deployment, automated ingestion, or live advertising API is claimed.
