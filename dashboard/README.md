# Power BI dashboard — existing report walkthrough

The user's private original file is `E-Commerce_Sales_Intelligence working v2.pbix`. The report has five pages and 50 visual definitions verified from its saved package. No PBIX, DAX, column, relationship, query, or data refresh was modified in this portfolio edition. Opening and rendering Power BI Desktop was not available for validation here.

| Page | Visuals | What to explain in an interview |
|---|---:|---|
| Executive Overview | 13 | Executive sales, forecast, customer and marketing KPIs; explain full vs complete-month revenue |
| Sales Forecasting | 8 | Actual and forecast time series, forecast summary and model name; existing interval visuals are not validated for the latest winning model |
| Marketing Analytics | 11 | Campaign spend, synthetic matched revenue, CAC/ROAS; distinguish recorded purchases from attribution |
| Customer Segmentation | 9 | Customer group sizes/revenue, frequency, recency and monetary metrics; translate into testable retention actions |
| Model Performance | 9 | Model comparison by WAPE, MAE and RMSE; explain chronological validation |

## Snapshot caveat

The previous dashboard reported approximately 9.40M sales, 2.69M forecast and 11.71% WAPE. The archived Python case-study summary reports 9.41M full-period revenue (9.40M complete-month), 2.72M point forecast and 11.08% rolling WAPE. These are different snapshot/version contexts. No DAX execution or reconciliation of filter context is claimed. The 2.65M marketing figure matches synthetic delivered revenue in the original Meta reporting period; the exact Power BI card definition is not independently confirmed.

ROAS and CAC are methodology demonstrations only, not actual business outcomes. The archived winning model has blank prediction bounds. Present this honestly even if a historical report still shows an interval visual.

## Sharing the report

The public repository deliberately excludes PBIX files and private advertising data. Keep the original PBIX locally for interviews. If sharing screenshots, review every page, filters, and labels for confidential campaign/account information; obtain permission for any non-fictional content. A screenshot is optional and does not require editing the report. Do not attach a raw PBIX to a public repository without embedded-data and source-path review. Screenshots can be placed in `dashboard/screenshots/` with descriptive filenames once reviewed; none are bundled here because live-rendered, publication-cleared screenshots were unavailable.

If you later choose to refresh the report, work on a separate backup copy, verify source paths and schema, and compare outputs to their corresponding scope. WAPE is already in percentage points in the existing CSV; percentage display formatting must account for that. This is an optional future QA task, not part of the current documentation release.
