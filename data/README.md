# Data dictionary and provenance

This project retains the existing independent fictional demo and the supplied synthetic e-commerce order case study. No source data was generated or modified for this documentation package.

## Inputs

| File | Status | Purpose |
|---|---|---|
| `sample/rozen_orders.csv` | Original supplied synthetic case-study orders (8,019 rows, 17 fields) | Saved case-study sales and customer results |
| `sample/orders.csv` | Existing independent fictional demo | Public reproducibility |
| `sample/meta.csv` | Existing independent fictional campaign demo (3 campaign rows) | Public reproducibility; **not** the original Meta export |
| `raw/RozenOutfits_Synthetic_Order_Dataset.csv` | Local input path required by original pipeline | Optional reproduction of the case study |
| `raw/meta_ads_campaigns.csv` | User's original authorized Meta export; not committed | Optional reproduction of full original-input pipeline |

## Order data dictionary

One row per unique order ID (not multiple line items). 8,019 records from 30 October 2023 to 30 November 2026. All source rows are explicitly synthetic.

| Column | Type | Description |
|---|---|---|
| `order_id` | string | Unique synthetic order identifier |
| `order_date` | datetime | Order timestamp |
| `customer_id` | string | Synthetic customer identifier |
| `product_id` | string | Product identifier |
| `product_name` | string | Product description |
| `category` | string | Product category |
| `quantity` | integer | Units in recorded order |
| `unit_price_bdt` | numeric | Unit price in BDT |
| `discount_pct` | numeric | Discount fraction as recorded |
| `discount_amount_bdt` | numeric | Discount amount |
| `shipping_fee_bdt` | numeric | Shipping charge |
| `order_total_bdt` | numeric | Total recorded order amount in BDT; not profit |
| `payment_method` | string | Recorded payment method |
| `order_status` | string | Delivered, Returned, Cancelled, Processing |
| `campaign_source` | string | Assigned synthetic marketing-source label; not validated attribution |
| `customer_city` | string | Synthetic delivery city |
| `is_synthetic` | boolean | True for all case-study rows |

Only Delivered orders count as revenue, RFM and first-observed acquisition in the original analytics code.

## Meta Ads export dictionary

The original file was named `RozenOutfits-Campaigns-30-Oct-2023-30-Nov-2026(1).csv` at upload, but the internal reporting window is 11 April 2026 to 30 November 2026. It has 20 rows (including one unnamed total row), 27 columns. The code uses the following:

| Column | Purpose |
|---|---|
| `Campaign name` | Name normalized to match source labels; unnamed summary row removed |
| `Amount spent (USD)` | Reported campaign spending; converted with 122 BDT/USD |
| `Result indicator` | Defines how to interpret Results; only purchase indicator is counted as reported purchases |
| `Results` | Recorded count of the specified result event |
| `Reporting starts`, `Reporting ends` | Reporting window verified during audit; not used to automatically align the original pipeline |

No verified attributed order revenue is established from this export. Campaign labels and dates differ from the synthetic order source. Purchase results are not necessarily delivered orders, distinct customers or new customers.

## Optional local reproduction (not required to use the archived results)

The independently fictional demo is already runnable with `python run_pipeline.py --demo`. For the original-input mode only, use authorized files copied locally:

1. Copy the existing supplied synthetic order file to `data/raw/RozenOutfits_Synthetic_Order_Dataset.csv` (or use the identical case-study input in sample if that version is intended).
2. Place the original, authorized Meta export at `data/raw/meta_ads_campaigns.csv`. Do not substitute the 3-row demo file.
3. From the root, run `python run_pipeline.py` and optionally `python scripts/holdout.py` for the retrospective order-forecast holdout.
4. Keep the created outputs separate from archived results and the existing PBIX. No current project changes are required for the portfolio release.

Raw inputs and generated outputs are ignored by Git. Existing synthetic sample files are retained with their original names and contents; review any brand/product/campaign labels before publishing if permission is uncertain. MIT software licensing does not override data rights.
