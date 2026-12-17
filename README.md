# E-commerce Sales Forecasting & Marketing Analytics

**Portfolio project | Python · Time series · RFM · Marketing analytics · Power BI integration**

An end-to-end analytics pipeline for delivered-order revenue forecasting, customer segmentation and advertising purchase-cost analysis. The bundled demonstration uses independently generated fictional data, not actual Rozen Outfits transactions or advertising records.

![Demo revenue forecast](results/forecast_vs_actual.png)

## Business questions

- What is the expected revenue over the next six months?
- Which customer segments deserve retention or win-back experiments?
- Which purchase-tracked campaigns have high acquisition costs or no reported purchases?

## Quick start

Python 3.13 was used for local verification. From the repository root:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
python run_pipeline.py --demo
```

No external dataset or credentials are needed for demo mode. Outputs appear in `outputs/demo/`. Regenerate the deterministic sample with `python scripts/generate_demo.py`.

For original inputs, follow [the data dictionary](data/README.md) and run `python run_pipeline.py` without `--demo`. The supplied synthetic order file is included separately; the advertising export is private. Use only authorized data.

## Methodology

1. Validate order identifiers, totals and required fields; retain delivered orders only.
2. Aggregate monthly revenue, excluding the original partial first month. The input must end on a complete month; verify coverage before running.
3. Compare naive, three-month moving average, seasonal naive, damped Holt-Winters and damped ETS using expanding-window backtests (24-month minimum training, six-month horizon). Select by mean origin WAPE, refit on all history. ETS intervals are model-based nominal 95% intervals; other winners have no interval rather than fabricated bounds.
4. Score RFM using tie-preserving midrank percentiles and rule-based segments.
5. Separate purchase-event advertising metrics from illustrative cross-source ROAS/CAC, which are not validated attribution measures.

## Demonstration results

| Model | MAE (BDT) | RMSE (BDT) | Mean WAPE (%) |
|---|---:|---:|---:|
| Holt_Winters_Damped | 14,775.05 | 17,574.53 | 5.53 |
| ETS_Damped | 15,049.40 | 17,794.21 | 5.63 |
| MA_3m | 43,507.72 | 49,332.94 | 16.13 |
| Naive | 47,297.35 | 54,546.34 | 17.37 |
| Seasonal_Naive | 49,853.45 | 51,949.81 | 18.60 |

These scores are for the fictional sample only. Model selection and evaluation use the same backtest; they are not an independent final holdout estimate. See [results](results/) for reproducible aggregate outputs.

## Business recommendations

Use forecast scenarios for inventory planning, test retention offers on valuable inactive customers with a control group, and investigate purchase-tracked campaigns with spend but zero purchases. These are proposed actions, not measured business impact.

## Repository guide

| Path | Purpose |
|---|---|
| `src/` | Reusable analytics modules |
| `tests/` | Automated correctness checks |
| `scripts/` | Reproducible sample generator |
| `data/sample/` | Fictional input CSVs |
| `results/` | Selected demo outputs and chart |
| `dashboard/` | Power BI build instructions |
| `.github/workflows/` | CI configuration |

## Limitations

Only 37 months of demo history; overlapping backtest windows; no independent holdout; no causal attribution; fixed illustrative USD/BDT rate; no validated prediction interval coverage. The original case study has now been rerun; the PBIX still requires Desktop verification. 

## Author and license

Asmaul Haque · [GitHub](https://github.com/asmaulhaqueantu) · MIT (see LICENSE).

## Rozen synthetic order case study

The supplied order file contains 8,019 explicitly synthetic records. Delivered-only totals: BDT 9,410,082.23, 4,660 orders, 2,344 customers, AOV BDT 2,019.33. The 37 complete months (Nov 2023–Nov 2026) yield mean six-month rolling WAPE 11.08% for damped Holt-Winters. A separate chronological split selects the model on history through May 2026, then evaluates June–November 2026: WAPE 9.68%, MAE BDT 31,814.75. This is a retrospective holdout, not a prospective blind test, since the project previously examined the full dataset. See [case study outputs](results/rozen/).

![Rozen synthetic forecast](results/rozen/forecast_vs_actual.png)

To reproduce the order case study locally, copy `data/sample/rozen_orders.csv` to `data/raw/RozenOutfits_Synthetic_Order_Dataset.csv`, supply an authorized Meta export as `data/raw/meta_ads_campaigns.csv`, and run `python run_pipeline.py` and `python scripts/holdout.py`. The public demo remains fully runnable without private inputs. The supplied advertising export and PBIX are deliberately excluded from the public package pending permission and embedded-data review. A separate private package contains them. Do not interpret synthetic revenue as real sales or join it to actual ad spend to claim ROAS. The original dashboard has five pages and 50 visual definitions; it has not been refreshed or visually validated here.

## Notebook and portfolio documentation

- [Demo notebook](notebooks/demo.ipynb)
- [Business insights and dashboard version caveat](docs/business_insights.md)
- [CV and LinkedIn text](docs/portfolio.md)
