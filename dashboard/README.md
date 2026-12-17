# Power BI dashboard integration

The supplied PBIX contains Executive Overview (13 visuals), Sales Forecasting (8), Marketing Analytics (11), Customer Segmentation (9), and Model Performance (9). Only report definitions were inspected; Desktop rendering, DAX and refresh remain unverified. The original PBIX is included only in the private package pending publication clearance.

1. Run `python run_pipeline.py` with authorized inputs.
2. Open the original PBIX in Power BI Desktop. In Transform Data > Data source settings, update each source path to the corresponding local output CSV. Inspect existing queries before replacing any schema.
3. Refresh and compare against `results/rozen/overview.csv`, `backtest_summary.csv`, `forecast_next_6m.csv` and `rfm_segment_summary.csv`. WAPE is stored in percentage points; divide by 100 for percentage formatting.
4. The current winner has no validated interval; remove old interval visuals or clearly mark them unavailable. Label all sales data synthetic. Do not present cross-source ROAS/CAC as actual performance.
5. Review embedded data, remove confidential campaign information, export page screenshots, and save a publication-safe PBIX only after authorization.
