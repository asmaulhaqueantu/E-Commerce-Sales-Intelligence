"""Load and clean the raw order and Meta Ads files."""
import pandas as pd

from . import config


def normalise_name(series: pd.Series) -> pd.Series:
    """Lower-case and collapse whitespace so campaign names match across sources."""
    return (series.astype("string").fillna("unknown")
                  .str.replace(r"\s+", " ", regex=True)
                  .str.strip()
                  .str.lower())


def load_orders(path=config.ORDERS_FILE) -> pd.DataFrame:
    """Load all orders with parsed dates and normalised campaign names."""
    orders = pd.read_csv(path, parse_dates=["order_date"])
    required = {"order_id", "customer_id", "order_date", "order_status", "order_total_bdt", "campaign_source"}
    if missing := required - set(orders):
        raise ValueError(f"Missing order columns: {missing}")
    orders["order_total_bdt"] = pd.to_numeric(orders["order_total_bdt"], errors="raise")
    if orders[list(required - {"campaign_source"})].isna().any().any() or orders.order_id.duplicated().any() or (orders.order_total_bdt < 0).any():
        raise ValueError("Orders require unique IDs, nonmissing fields and nonnegative totals")
    orders["campaign_source"] = normalise_name(orders["campaign_source"])
    return orders


def load_delivered_orders(path=config.ORDERS_FILE) -> pd.DataFrame:
    """Return only delivered orders.

    Returned, cancelled and processing orders are not counted as revenue.
    """
    orders = load_orders(path)
    return orders.loc[orders["order_status"] == "Delivered"].copy()


def load_meta_campaigns(path=config.META_FILE) -> pd.DataFrame:
    """Load the Ads Manager campaign export, dropping the total row."""
    meta = pd.read_csv(path)
    meta = meta.dropna(subset=["Campaign name"]).copy()  # the export's total row has no name
    meta["Campaign name"] = normalise_name(meta["Campaign name"]).replace(config.NAME_MAP)
    meta["Amount spent (USD)"] = pd.to_numeric(
        meta["Amount spent (USD)"], errors="coerce").fillna(0.0)
    meta["Results"] = pd.to_numeric(meta["Results"], errors="coerce").fillna(0.0)
    return meta
