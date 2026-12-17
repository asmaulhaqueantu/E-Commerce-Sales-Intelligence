"""RFM (Recency, Frequency, Monetary) customer segmentation."""
import pandas as pd


def _quintile_score(series: pd.Series, labels: list) -> pd.Series:
    """Score values 1-5 by quintile. Midrank percentiles preserve ties."""
    percentile = (series.rank(method="average") - 0.5) / len(series)
    return (percentile * 5).astype(int).clip(0, 4).map(dict(enumerate(labels)))


def assign_segment(row: pd.Series) -> str:
    """Map R and F/M scores to a business segment."""
    r, fm = row["R_score"], row["FM_score"]
    if r >= 4 and fm >= 4:
        return "Champions"
    if r >= 3 and fm >= 3:
        return "Loyal Customers"
    if r >= 4 and row["Frequency"] == 1:
        return "New Customers"
    if r >= 4:
        return "Potential Loyalists"
    if r == 3:
        return "Need Attention"
    if fm >= 3:
        return "At Risk"
    if fm >= 2:
        return "Hibernating"
    return "Lost"


def build_rfm(delivered: pd.DataFrame) -> pd.DataFrame:
    """One row per customer with RFM values, scores and segment."""
    snapshot = delivered["order_date"].max() + pd.Timedelta(days=1)

    rfm = (delivered.groupby("customer_id")
                    .agg(Recency=("order_date", lambda x: (snapshot - x.max()).days),
                         Frequency=("order_id", "nunique"),
                         Monetary=("order_total_bdt", "sum"))
                    .reset_index())

    # Lower recency is better, so the labels are reversed.
    rfm["R_score"] = _quintile_score(rfm["Recency"], labels=[5, 4, 3, 2, 1])
    rfm["F_score"] = _quintile_score(rfm["Frequency"], labels=[1, 2, 3, 4, 5])
    rfm["M_score"] = _quintile_score(rfm["Monetary"], labels=[1, 2, 3, 4, 5])
    rfm["FM_score"] = (rfm["F_score"] + rfm["M_score"]) / 2
    rfm["Segment"] = rfm.apply(assign_segment, axis=1)
    return rfm


def segment_summary(rfm: pd.DataFrame) -> pd.DataFrame:
    """Customer and revenue share by segment, largest revenue first."""
    summary = rfm.groupby("Segment").agg(
        Customers=("customer_id", "count"),
        Avg_Recency_days=("Recency", "mean"),
        Avg_Frequency=("Frequency", "mean"),
        Avg_Monetary_BDT=("Monetary", "mean"),
        Total_Revenue_BDT=("Monetary", "sum"),
    )
    summary["Customer_Share_%"] = summary["Customers"] / summary["Customers"].sum() * 100
    summary["Revenue_Share_%"] = summary["Total_Revenue_BDT"] / summary["Total_Revenue_BDT"].sum() * 100
    return summary.sort_values("Total_Revenue_BDT", ascending=False).round(1)
