# Business insights and decision recommendations

All order-derived figures describe the synthetic case study. Recommendations are proposed experiments or planning actions, not measured business improvements.

| Observation | Interpretation | Proposed action | Measure of success |
|---|---|---|---|
| 4,660 of 8,019 orders delivered (58.1%); 1,115 cancelled, 1,137 returned, 1,107 processing | Synthetic order-status distribution highlights fulfillment as a decision area | Inspect reason codes and delivery workflows in a real implementation | Delivery completion, cancellation and return rates |
| 9.41M BDT full-period delivered revenue; 2,344 customers; AOV 2,019.33 BDT | Establishes an internally consistent synthetic baseline | Track delivered revenue, unique customers and AOV separately from total order value | Reconciled monthly sales KPI |
| 11.08% rolling WAPE for damped Holt-Winters vs 26.96% seasonal naive | Smoothing approach performed better than baseline on saved chronological evaluation | Use the six-month point forecast as an inventory planning scenario | Monthly realized WAPE, stock-outs and inventory carrying cost |
| 342 Champions + 493 Loyal Customers account for 53.1% of synthetic revenue | A relatively concentrated customer-value group | Test loyalty offers or early access; avoid blanket promotions | Incremental repeat purchase rate and margin vs control |
| 450 At Risk customers account for 25.1% of synthetic revenue | A potential win-back audience, not proof of future churn | Randomized reactivation campaign, with eligibility rules | Incremental conversion, profit, opt-outs |
| Campaign-name-based ROAS is anomalously high | Synthetic order labels and mismatched reporting windows prevent attribution | Report recorded purchase-event cost independently; request verified conversion value | Reconciled transactions, valid attribution and cost per reported purchase |

## Revenue coverage

- All order value across all statuses: BDT 16,217,258.10.
- Delivered: BDT 9,410,082.23; Returned: BDT 2,296,947.90; Cancelled: BDT 2,232,740.58; Processing: BDT 2,277,487.39.
- These other amounts are recorded synthetic order values, not realized revenue, losses, refunds, or profit.

## Suggested presentation

Start with the executive KPIs, explain delivered-only revenue and the complete-month filter, show the forecast/backtest together, describe RFM actions, then explain the marketing data-quality finding. Close with one honest limitation and how you would address it with real data. Do not imply that the portfolio delivered an ROI uplift.

For technical definitions and snapshot differences, see [technical methodology](technical_methodology.md) and [validation and limitations](validation_and_limitations.md).
