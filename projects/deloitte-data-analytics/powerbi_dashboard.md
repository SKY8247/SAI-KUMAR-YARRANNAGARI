# Power BI Dashboard — Customer Risk & Delinquency

## Dashboard Pages
1. **Overview:** Total Customers, Delinquency Rate %, Total Balance, High-Risk Customers (KPI cards)
2. **Risk Profiling:** Delinquency by Risk Profile (bar), customers by risk profile (donut), balance exposure by risk
3. **Trends:** Monthly delinquency trend (line), delinquency by region and age group (bar + slicers)

## DAX Measures
```DAX
Total Customers = DISTINCTCOUNT(customer_credit_data[customer_id])

Delinquent Customers =
CALCULATE([Total Customers], customer_credit_data[days_past_due] >= 30)

Delinquency Rate % =
DIVIDE([Delinquent Customers], [Total Customers]) * 100

Total Balance = SUM(customer_credit_data[balance])

High Risk Customers =
CALCULATE([Total Customers], customer_credit_data[risk_profile] = "High Risk")

Avg Utilization % =
AVERAGE(customer_credit_data[utilization_pct])
```

## Slicers
Month • Region • Age Group • Risk Profile
