"""Campaign-level spend, revenue and acquisition metrics.

Caveat: the order dataset is synthetic, and its campaign_source labels are not reconciled
with Meta's own purchase tracking. Revenue-based ROAS and CAC are therefore methodology
demonstrations, not reported business performance. Meta's own purchase counts are reported
separately by meta_sales_summary.
"""
import numpy as np
import pandas as pd

from . import config


def first_orders(delivered: pd.DataFrame) -> pd.DataFrame:
    """Each customer's first delivered order, which defines their acquisition campaign."""
    return (delivered.sort_values("order_date")
                     .drop_duplicates("customer_id", keep="first"))


def build_campaign_table(delivered: pd.DataFrame, meta: pd.DataFrame,
                         usd_to_bdt: float = config.USD_TO_BDT) -> pd.DataFrame:
    """One row per campaign with spend, revenue, new customers, ROAS, CAC and AOV."""
    spend = (meta.groupby("Campaign name", as_index=False)
                 .agg(spend_usd=("Amount spent (USD)", "sum"))
                 .rename(columns={"Campaign name": "campaign_source"}))
    spend["spend_bdt"] = spend["spend_usd"] * usd_to_bdt

    revenue = (delivered.groupby("campaign_source", as_index=False)
                        .agg(revenue_bdt=("order_total_bdt", "sum"),
                             orders=("order_id", "nunique")))

    new_customers = (first_orders(delivered)
                     .groupby("campaign_source").size()
                     .rename("new_customers")
                     .reset_index())

    camp = (spend.merge(revenue, on="campaign_source", how="outer")
                 .merge(new_customers, on="campaign_source", how="left"))

    numeric = ["spend_usd", "spend_bdt", "revenue_bdt", "orders", "new_customers"]
    camp[numeric] = camp[numeric].fillna(0)

    camp["has_spend"] = camp["spend_bdt"] > 0
    camp["ROAS"] = np.where(camp["spend_bdt"] > 0,
                            camp["revenue_bdt"] / camp["spend_bdt"], np.nan)
    camp["CAC_bdt"] = np.where((camp["new_customers"] > 0) & camp["has_spend"],
                               camp["spend_bdt"] / camp["new_customers"], np.nan)
    camp["AOV_bdt"] = np.where(camp["orders"] > 0,
                               camp["revenue_bdt"] / camp["orders"], np.nan)

    return camp.sort_values("spend_bdt", ascending=False).reset_index(drop=True)


def overall_summary(camp: pd.DataFrame, delivered: pd.DataFrame) -> pd.Series:
    """Blended and paid-only totals across all campaigns."""
    total_spend = camp["spend_bdt"].sum()
    total_revenue = delivered["order_total_bdt"].sum()
    paid_revenue = camp.loc[camp["has_spend"], "revenue_bdt"].sum()

    all_new = first_orders(delivered)["customer_id"].nunique()
    paid_new = camp.loc[camp["has_spend"], "new_customers"].sum()

    return pd.Series({
        "Total spend (BDT)": total_spend,
        "Total revenue, all sources (BDT)": total_revenue,
        "Blended ROAS": total_revenue / total_spend if total_spend else np.nan,
        "Paid-campaign revenue (BDT)": paid_revenue,
        "Paid ROAS": paid_revenue / total_spend if total_spend else np.nan,
        "Blended CAC (BDT)": total_spend / all_new if all_new else np.nan,
        "Paid CAC (BDT)": total_spend / paid_new if paid_new else np.nan,
        "Share of new customers from campaigns without Meta spend (%)":
            (all_new - paid_new) / all_new * 100 if all_new else np.nan,
    })


def meta_sales_summary(meta: pd.DataFrame) -> dict:
    """Meta purchase-event rows only; campaign names do not establish objectives."""
    sales = meta[meta["Result indicator"] == config.PURCHASE_INDICATOR]
    spend = sales["Amount spent (USD)"].sum()
    purchases = sales.loc[sales["Result indicator"] == config.PURCHASE_INDICATOR,
                          "Results"].sum()
    return {
        "sales_campaigns": int(len(sales)),
        "spend_usd": float(spend),
        "purchases": float(purchases),
        "cost_per_purchase_usd": float(spend / purchases) if purchases else np.nan,
    }


def name_mismatches(delivered: pd.DataFrame, meta: pd.DataFrame) -> tuple[list, list]:
    """Campaign names found in only one of the two sources, for manual review."""
    order_names = set(delivered["campaign_source"].unique())
    meta_names = set(meta["Campaign name"].unique())
    return sorted(order_names - meta_names), sorted(meta_names - order_names)


def purchase_campaigns(meta):
    sales = meta.loc[meta["Result indicator"] == config.PURCHASE_INDICATOR]
    result = sales.groupby("Campaign name", as_index=False).agg(spend_usd=("Amount spent (USD)", "sum"), purchases=("Results", "sum"))
    result["cost_per_purchase_usd"] = result.spend_usd / result.purchases.replace(0, np.nan)
    return result
