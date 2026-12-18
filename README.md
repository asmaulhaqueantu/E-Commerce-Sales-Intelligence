# E-Commerce Sales Intelligence

**End-to-end analytics portfolio | Python · Time-series forecasting · RFM · Marketing analytics · Power BI**

An analytical decision-support project for an e-commerce scenario based on Rozen Outfits. It combines a reproducible Python pipeline, chronological model evaluation, customer segmentation, marketing metric validation, and a five-page Power BI report. The project demonstrates how to turn transaction-level data into decision-ready metrics **without confusing synthetic results with verified business performance**.

> **Scope and provenance:** All 8,019 case-study orders are synthetic. The separate original Meta Ads export has a shorter reporting window and is not reconciled with those orders. The bundled demo uses entirely fictional orders and advertising data. Neither the original Meta export nor the existing PBIX is distributed in this repository.

## Project highlights

| Metric | Verified case-study result | Interpretation |
|---|---:|---|
| All order records | 8,019 | Includes all order statuses |
| Delivered orders | 4,660 | Revenue and RFM population |
| Delivered customers | 2,344 | Distinct synthetic customer IDs |
| Full-period delivered revenue | BDT 9,410,082.23 | 30 Oct 2023 – 30 Nov 2026 |
| Complete-month delivered revenue | BDT 9,398,274.34 | Nov 2023 – Nov 2026; excludes partial October |
| Average order value | BDT 2,019.33 | Full-period delivered revenue / orders |
| Best rolling-backtest WAPE | 11.08% | Damped Holt-Winters; lower is better |
| Retrospective six-month holdout WAPE | 9.68% | Jun–Nov 2026; not a prospective blind test |
| Next six-month forecast | BDT 2,720,929.84 | Dec 2026 – May 2027, point predictions |
| RFM segments | 8 | Rule-based, not a trained classifier |

## 1. Business problem and objectives

An e-commerce analyst needs to understand recorded delivered revenue, anticipate sales demand, identify customers for retention, and evaluate advertising performance responsibly. This project answers:

- What is the historical revenue trend and a plausible six-month forecast?
- Which forecasting approach performs best on chronological validation?
- Which customer segments contribute most to synthetic revenue?
- Which marketing metrics can be measured directly, and which cannot be trusted without attribution and date alignment?
- How can an executive consume these results through a Power BI dashboard?

This is a portfolio decision-support prototype, not a production revenue reporting system or evidence of achieved commercial impact.

## 2. Data and architecture

| Source | Grain / coverage | Use |
|---|---|---|
| `data/sample/rozen_orders.csv` | One unique synthetic order ID per row; 8,019 records, 17 columns; 30 Oct 2023 – 30 Nov 2026 | Case-study sales, forecasting, RFM |
| Original Meta campaign export (private) | 19 named campaign rows plus one total row; 11 Apr – 30 Nov 2026 | Marketing audit; spend and reported purchase events |
| `data/sample/orders.csv` + `meta.csv` | Independently generated fictional demo | Reproducible public pipeline exercise |

See the [data dictionary](data/README.md) for fields and [metric definitions](docs/technical_methodology.md) for the exact calculations.

```mermaid
flowchart LR
    A[Synthetic order CSV] --> B[Validate and retain delivered orders]
    C[Meta campaign CSV] --> D[Normalize names and spend]
    B --> E[Monthly revenue and time-series models]
    B --> F[RFM segmentation]
    B --> G[Campaign metric demonstration]
    D --> G
    D --> H[Purchase-event metrics]
    E --> I[CSV outputs and forecast chart]
    F --> I
    G --> I
    H --> I
    I --> J[Power BI report]
```

Python modules separate configuration, loading, forecasting, evaluation, segmentation, and advertising calculations. This makes the workflow inspectable and reusable.

## 3. Sales forecasting and model selection

The pipeline aggregates delivered orders by calendar month and excludes the incomplete first month (October 2023). It compares five methods using expanding-window, six-month rolling-origin backtests: minimum training history of 24 months, eight evaluation origins across the 37 complete months. Each origin is trained only on the history available at that time.

| Forecast model | Mean MAE (BDT) | Mean RMSE (BDT) | Mean WAPE |
|---|---:|---:|---:|
| **Damped Holt-Winters** | **38,861.57** | **43,054.24** | **11.08%** |
| Damped ETS | 44,608.03 | 49,696.90 | 12.67% |
| 3-month moving average | 79,691.77 | 88,863.35 | 22.82% |
| Naive | 80,687.22 | 91,767.80 | 23.25% |
| Seasonal naive | 94,373.67 | 103,678.08 | 26.96% |

MAE and RMSE report errors in BDT. WAPE measures absolute errors relative to the actual revenue volume; the mean is calculated across forecast origins. The winner is refitted on all 37 complete months. The existing retrospective holdout result (9.68% WAPE) evaluates June–November 2026 after selection on earlier history. The holdout was examined retrospectively and must not be called an independent prospective validation.

![Saved synthetic case-study revenue forecast](results/rozen/forecast_vs_actual.png)

| Forecast month | Predicted delivered revenue (BDT) |
|---|---:|
| Dec 2026 | 458,885.87 |
| Jan 2027 | 430,783.05 |
| Feb 2027 | 346,812.85 |
| Mar 2027 | 434,688.49 |
| Apr 2027 | 515,180.06 |
| May 2027 | 534,579.50 |
| **Total** | **2,720,929.84** |

For this model the saved lower/upper 95% columns are empty; no valid uncertainty bounds are claimed. Forecasts are illustrative planning scenarios from synthetic data, not guaranteed sales.

## 4. Customer segmentation (RFM)

For each delivered customer, compute **Recency** (days since last delivered order), **Frequency** (unique delivered orders), and **Monetary** (total delivered order value). Score each on a tie-preserving quintile scale, reverse Recency, and apply business rules using the combined Frequency/Monetary score.

| Segment | Customers | Revenue share |
|---|---:|---:|
| Champions | 342 | 27.0% |
| Loyal Customers | 493 | 26.1% |
| At Risk | 450 | 25.1% |
| Hibernating | 266 | 6.6% |
| New Customers | 326 | 6.6% |
| Need Attention | 207 | 4.3% |
| Lost | 221 | 3.2% |
| Potential Loyalists | 39 | 1.0% |

Champions and Loyal Customers together account for approximately 53.1% of synthetic delivered revenue. The At Risk group represents a potential win-back test audience. These are hypotheses for retention experiments, not proven campaign outcomes. Shares may not sum to exactly 100% due to rounding.

## 5. Marketing analytics: managing the ROAS anomaly

The original workflow normalizes campaign names, aggregates spend, converts USD to BDT using a fixed 122 rate and matches by campaign name. It computes illustrative ROAS and CAC, while separately tracking Meta-reported purchase events based on the result indicator.

**Key audit finding:** the legacy dashboard's 168.64x Paid ROAS can be reproduced by the existing full-period cross-source calculation. It is not a credible real-world return on ad spend: the numerator is synthetic order revenue spanning a longer period, and spending covers only the original Meta reporting window. Matching names does not validate attribution.

The **2.65M BDT** displayed in a separate marketing view is consistent with total synthetic delivered revenue in the Meta reporting period (BDT 2,650,409.28), not necessarily paid-attributed revenue. The existing aligned export's illustrative ROAS is 46.18x, but aligning dates alone does not establish actual attribution. Dashboard measure/filter context has not been fully verified. No DAX, relationship, pipeline, or dataset was changed for this documentation release.

Only the original Meta purchase-event counts and cost per reported purchase can be summarized independently of the synthetic order data; they are not unique verified new customers or profit. True revenue ROAS would require verified purchase conversion values or an order-to-ad reconciliation with consistent cost and attribution windows.

More detail: [validation and limitations](docs/validation_and_limitations.md). Original marketing extracts and raw business data remain private.

## 6. Power BI dashboard

The existing Power BI report has five pages, verified from the saved report definitions:

| Page | Purpose |
|---|---|
| Executive Overview | Sales, forecast, customers, segments, illustrative marketing KPIs |
| Sales Forecasting | Actual versus forecast trend and forecast summary |
| Marketing Analytics | Campaign spend, revenue, ROAS/CAC as methodology demonstrations |
| Customer Segmentation | RFM customer and revenue distribution |
| Model Performance | Model comparison via MAE, RMSE, WAPE and backtest origins |

The original PBIX is retained separately and unchanged. Its visual definitions were inspected; live rendering, model refresh and DAX filter context were not verified in this environment. The historical dashboard reports approximately 9.40M complete-month sales, 2.69M forecast and 11.71% WAPE; updated saved Python results are 9.40M complete-month revenue, 2.72M forecast and 11.08% rolling WAPE. Do not present metrics from these different snapshots as one synchronized report. See [dashboard walkthrough and publication guidance](dashboard/README.md).

### Power BI Dashboard Gallery

> **Note:** These screenshots represent the existing Power BI dashboard snapshot. Sales and customer data are synthetic. Forecasting and segmentation results may differ from the updated Python pipeline. Marketing ROAS and CAC are illustrative and should not be interpreted as verified business performance.

#### Executive Overview

![Executive Overview](dashboard/screenshots/executive%20overview.png)

#### Sales Forecasting & Analysis

![Sales Forecasting](dashboard/screenshots/sales%20forecast.png)

*Historical forecast snapshot; prediction intervals have not been independently validated.*

#### Customer Segmentation & RFM Analysis

![Customer Segmentation](dashboard/screenshots/customer%20segmentation.png)

#### Marketing Performance & Analytics

![Marketing Analytics](dashboard/screenshots/marketing%20performance.png)

*Campaign attribution and revenue-based marketing metrics are illustrative.*

#### Model Performance & Evaluation

![Model Performance](dashboard/screenshots/model%20performance.png)

*The dashboard displays the earlier 11.71% WAPE result; the updated Python pipeline reports 11.08% mean rolling WAPE.*

## 7. Business recommendations

- Use the forecast as a demand-planning scenario; review monthly errors and stock constraints before commitments.
- Prioritize retention tests for Champions and Loyal Customers; test win-back offers for high-value At Risk customers with a control group.
- Review returned and cancelled orders to discover possible fulfilment issues; dataset status counts describe a synthetic scenario.
- Report actual advertising spend and purchase-event metrics independently until validated revenue attribution is available; do not use synthetic ROAS for real budget decisions.

See [business insights](docs/business_insights.md) for supporting figures and proposed measurement plans.

## 8. Reproduce the existing project

Python 3.13 was used in the original project setup. Install its preserved pinned dependencies in a virtual environment from the repository root:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
python run_pipeline.py --demo
```

No credentials or external data are required for the independent demo. Outputs are written to `outputs/demo/`. The original [demo notebook](notebooks/demo.ipynb) invokes the same Python pipeline.

The saved case-study outputs under [results/rozen](results/rozen/) are available without running anything. Optional local reproduction with authorized original inputs is described in [data/README.md](data/README.md). This documentation release does **not** retrain models or regenerate datasets. Existing tests and CI workflow are preserved; they were not rerun here because the selected runtime lacks the required packages.

## 9. Repository structure

```text
.
├── README.md
├── requirements.txt
├── LICENSE
├── .gitignore
├── .github/workflows/tests.yml
├── run_pipeline.py
├── src/                       # Original analytical modules
├── scripts/                   # Existing demo generator / holdout
├── tests/                     # Existing automated tests
├── data/
│   ├── README.md              # Data dictionary and privacy
│   ├── raw/                   # Local private inputs (ignored)
│   └── sample/                # Fictional demo + synthetic case study
├── notebooks/demo.ipynb
├── results/                   # Archived outputs and charts
│   └── rozen/                 # Case-study evidence
├── dashboard/README.md        # Existing five-page report guide
└── docs/
    ├── technical_methodology.md
    ├── validation_and_limitations.md
    ├── business_insights.md
    └── portfolio.md
```

## 10. Limitations and next steps

- Synthetic orders cannot establish real sales, customer behavior, profitability or marketing ROI.
- One order per unique ID is assumed; this is not a multi-line order model.
- Only 37 complete months; few seasonal cycles, overlapping backtest windows and retrospective model selection limit generalization.
- No external features such as promotion, inventory, price changes or holidays; no validated uncertainty bounds for the winning model.
- A fixed currency conversion is not historical FX accounting; missing/invalid spend becomes zero in the original loader.
- Campaign-name matching, first observed delivered orders and inconsistent dates prevent validated paid attribution or acquisition-cost measurement.
- Existing dashboard snapshot is not synchronized with the archived updated forecast outputs; verify rendering/filters before using it operationally.
- Results are analytical demonstrations; recommendations require controlled testing and actual business data.

These are deliberate disclosures, not tasks required to finish this portfolio edition. See the [full audit](docs/validation_and_limitations.md).

## Author and use

**Asmaul Haque** · [GitHub](https://github.com/asmaulhaqueantu)

The existing MIT license covers the repository's software; it does not grant permission to redistribute third-party data, confidential advertising details, trademarks or embedded PBIX data. Review the case-study name/campaign labels and any derived advertising results for publication permission. Do not upload original private files. A separate personal interview guide accompanies this portfolio package.
