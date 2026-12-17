# Data

Raw files go in `data/raw/`. They are not committed to the repository. The order dataset is synthetic.

## 1. `RozenOutfits_Synthetic_Order_Dataset.csv`

One row per order line. 8,019 orders from 30 October 2023 to November 2026.

| Column | Type | Description |
|---|---|---|
| `order_id` | string | Unique order identifier |
| `order_date` | datetime | Order timestamp |
| `customer_id` | string | Customer identifier |
| `product_id`, `product_name`, `category` | string | Product details |
| `quantity` | int | Units ordered |
| `unit_price_bdt` | float | Price per unit, BDT |
| `discount_pct`, `discount_amount_bdt` | float | Discount applied |
| `shipping_fee_bdt` | float | Shipping charge, BDT |
| `order_total_bdt` | float | Final amount paid, BDT |
| `payment_method` | string | Cash on Delivery, bKash, Nagad and others |
| `order_status` | string | `Delivered`, `Returned`, `Cancelled` or `Processing` |
| `campaign_source` | string | Campaign credited with the order |
| `customer_city` | string | Delivery city |
| `is_synthetic` | bool | Always `True` in this dataset |

Only `Delivered` orders are used for revenue, RFM and acquisition metrics.

## 2. `meta_ads_campaigns.csv`

Ads Manager campaign export, saved under this name. The pipeline uses these columns:

| Column | Description |
|---|---|
| `Campaign name` | Campaign name. The total row (empty name) is removed. |
| `Amount spent (USD)` | Spend in USD |
| `Result indicator` | The event counted as a result, such as `actions:offsite_conversion.fb_pixel_purchase` |
| `Results` | Number of results for that indicator |
| `Link clicks` | Link clicks |
| `Reporting starts`, `Reporting ends` | Reporting window |

The export must include the purchase indicator for the sales campaigns. Add *Purchases* and *Purchase conversion value* columns in Ads Manager if you want revenue-based ROAS from Meta.

## Public demonstration

`sample/orders.csv` and `sample/meta.csv` are independent fictional inputs generated with seed 42. They contain only the fields used by the pipeline, not all optional fields described above. No original business records are included. Demo campaign purchase indicators are fictional. Run `python run_pipeline.py --demo`.
