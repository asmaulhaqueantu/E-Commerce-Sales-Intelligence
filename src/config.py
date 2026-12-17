"""Central configuration: paths, constants and name mappings."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
OUTPUT_DIR = ROOT / "outputs"

ORDERS_FILE = RAW_DIR / "RozenOutfits_Synthetic_Order_Dataset.csv"
META_FILE = RAW_DIR / "meta_ads_campaigns.csv"

# Meta spend is reported in USD; order revenue is in BDT. Update to the current rate.
USD_TO_BDT = 122.0

# Forecasting
FIRST_FULL_MONTH = "2023-11-01"  # October 2023 contains only a few days of orders
SEASONAL_PERIODS = 12
FORECAST_HORIZON = 6
BACKTEST_HORIZON = 6
MIN_TRAIN_MONTHS = 24

# Meta's own purchase event, as it appears in the Ads Manager export
PURCHASE_INDICATOR = "actions:offsite_conversion.fb_pixel_purchase"

# Campaign names that differ slightly between Meta and the order system.
# Keys and values must already be normalised (lower case, single spaces).
NAME_MAP = {
    "rz-pre-002_watch_sales_asc_aug2026 sales campaign": "rz-pre-002_watch_sales_asc_aug2026",
}
