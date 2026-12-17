"""Run the full analysis: forecasting, RFM segmentation and Meta Ads metrics.

Usage (from the repository root):
    python run_pipeline.py
"""
import matplotlib

matplotlib.use("Agg")  # save charts without opening windows
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

from src import config  # noqa: E402
from src.data_loader import load_delivered_orders, load_meta_campaigns  # noqa: E402
from src.forecasting import (  # noqa: E402
    build_monthly_revenue,
    fit_final_ets,
    MODELS,
    rolling_backtest,
    summarise_backtest,
)
from src.meta_ads import (  # noqa: E402
    build_campaign_table,
    meta_sales_summary,
    name_mismatches,
    overall_summary,
    purchase_campaigns,
)
from src.rfm import build_rfm, segment_summary  # noqa: E402


def plot_forecast(monthly: pd.Series, forecast: pd.DataFrame, path) -> None:
    """Actual revenue, forecast and 95% interval on one chart."""
    future = pd.to_datetime(forecast["month"])
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(monthly.index, monthly.values, color="black", label="Actual")
    ax.plot(future, forecast["forecast_bdt"], "--", color="tab:blue", label="Forecast")
    ax.fill_between(future.to_numpy(), forecast["lower_95_bdt"].to_numpy(dtype=float), forecast["upper_95_bdt"].to_numpy(dtype=float),
                    color="tab:blue", alpha=0.2, label="95% prediction interval")
    ax.axvline(monthly.index[-1], color="grey", linestyle=":")
    ax.set_title("Monthly delivered revenue: actual and 6-month forecast")
    ax.set_ylabel("BDT")
    ax.legend()
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def run_forecasting(delivered: pd.DataFrame) -> None:
    out = config.OUTPUT_DIR
    monthly = build_monthly_revenue(delivered)
    print(f"Full months of revenue: {len(monthly)} "
          f"({monthly.index[0]:%Y-%m} to {monthly.index[-1]:%Y-%m})")

    backtest = rolling_backtest(monthly)
    summary = summarise_backtest(backtest)
    print("\nRolling-origin backtest (mean across origins):")
    print(summary.round(2).to_string())
    backtest.round(4).to_csv(out / "backtest_detail.csv", index=False)
    summary.round(4).to_csv(out / "backtest_summary.csv")

    winner = summary.index[0]
    if winner == "ETS_Damped":
        forecast = fit_final_ets(monthly)
    else:
        future = pd.date_range(monthly.index[-1] + pd.offsets.MonthBegin(1), periods=config.FORECAST_HORIZON, freq="MS")
        forecast = pd.DataFrame({"month": future.strftime("%Y-%m"), "forecast_bdt": MODELS[winner](monthly, config.FORECAST_HORIZON).clip(min=0), "lower_95_bdt": float("nan"), "upper_95_bdt": float("nan")})
    forecast["model"] = winner
    print("\n6-month forecast (BDT):")
    print(forecast.to_string(index=False))
    forecast.to_csv(out / "forecast_next_6m.csv", index=False)

    actual = monthly.rename("actual_bdt").rename_axis("month").reset_index()
    actual["month"] = actual["month"].dt.strftime("%Y-%m")
    actual.to_csv(out / "actual_monthly.csv", index=False)

    plot_forecast(monthly, forecast, out / "forecast_vs_actual.png")


def run_rfm(delivered: pd.DataFrame) -> None:
    out = config.OUTPUT_DIR
    rfm = build_rfm(delivered)
    summary = segment_summary(rfm)
    print(f"\nRFM segments for {len(rfm):,} customers:")
    print(summary.to_string())
    rfm.to_csv(out / "rfm_segments.csv", index=False)
    summary.to_csv(out / "rfm_segment_summary.csv")


def run_meta(delivered: pd.DataFrame, meta: pd.DataFrame) -> None:
    out = config.OUTPUT_DIR
    camp = build_campaign_table(delivered, meta)
    overall = overall_summary(camp, delivered)
    sales = meta_sales_summary(meta)
    only_orders, only_meta = name_mismatches(delivered, meta)

    print("\nMeta Ads: overall (revenue-based values are not reliable, see README):")
    print(overall.round(2).to_string())
    print("\nMeta's own purchase data (sales campaigns):")
    for key, value in sales.items():
        print(f"  {key}: {value:.2f}" if isinstance(value, float) else f"  {key}: {value}")

    print(f"\nNames only in orders ({len(only_orders)}):")
    for name in only_orders:
        print("  -", name)
    print(f"\nNames only in Meta export ({len(only_meta)}):")
    for name in only_meta:
        print("  -", name)

    purchase_campaigns(meta).to_csv(out / "meta_purchase_by_campaign.csv", index=False)
    camp.round(4).to_csv(out / "meta_roas_cac_by_campaign.csv", index=False)
    overall.round(4).to_csv(out / "meta_overall_summary.csv", header=["value"])


def main() -> None:
    config.OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--demo", action="store_true", help="Use bundled synthetic demonstration data")
    args = parser.parse_args()
    if args.demo:
        config.OUTPUT_DIR = config.ROOT / "outputs" / "demo"
        config.OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        delivered = load_delivered_orders(config.ROOT / "data/sample/orders.csv")
        meta = load_meta_campaigns(config.ROOT / "data/sample/meta.csv")
    else:
        delivered = load_delivered_orders()
        meta = load_meta_campaigns()
    if delivered.empty:
        raise ValueError("No delivered orders")
    pd.DataFrame([{"revenue_bdt": delivered.order_total_bdt.sum(), "orders": delivered.order_id.nunique(), "customers": delivered.customer_id.nunique(), "aov_bdt": delivered.order_total_bdt.mean()}]).to_csv(config.OUTPUT_DIR / "overview.csv", index=False)

    run_forecasting(delivered)
    run_rfm(delivered)
    run_meta(delivered, meta)

    print(f"\nAll outputs written to {config.OUTPUT_DIR}")


if __name__ == "__main__":
    main()
