"""Sales Performance Analysis.

Cleans a sample sales dataset, calculates KPIs, and saves charts + a summary.
Run: python analysis.py
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE = Path(__file__).parent
DATA = BASE / "data" / "sales_data.csv"
OUT = BASE / "output"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA, parse_dates=["order_date"])
df = df.drop_duplicates().dropna(subset=["order_date", "product", "region"])
df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce").fillna(0)
df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce").fillna(0)
df["discount_pct"] = pd.to_numeric(df["discount_pct"], errors="coerce").fillna(0)
df["revenue"] = df["quantity"] * df["unit_price"] * (1 - df["discount_pct"] / 100)
df["month"] = df["order_date"].dt.to_period("M").astype(str)

total_revenue = df["revenue"].sum()
total_orders = df["order_id"].nunique()
avg_order_value = total_revenue / total_orders
monthly = df.groupby("month")["revenue"].sum()
category = df.groupby("category")["revenue"].sum().sort_values(ascending=False)
region = df.groupby("region")["revenue"].sum().sort_values(ascending=False)
top_products = df.groupby("product")["revenue"].sum().sort_values(ascending=False).head(5)

monthly.plot(kind="line", marker="o", title="Monthly Revenue")
plt.ylabel("Revenue (INR)"); plt.tight_layout()
plt.savefig(OUT / "monthly_revenue.png"); plt.close()

category.plot(kind="bar", title="Revenue by Category")
plt.ylabel("Revenue (INR)"); plt.tight_layout()
plt.savefig(OUT / "revenue_by_category.png"); plt.close()

summary = f"""# Sales Insights (Sample Data)

- **Total revenue:** INR {total_revenue:,.0f}
- **Total orders:** {total_orders}
- **Average order value:** INR {avg_order_value:,.0f}
- **Best category:** {category.index[0]} (INR {category.iloc[0]:,.0f})
- **Best region:** {region.index[0]} (INR {region.iloc[0]:,.0f})
- **Top product:** {top_products.index[0]} (INR {top_products.iloc[0]:,.0f})

## Business takeaways
- Focus promotions on the best-performing category and region.
- Investigate low-revenue months and repeat the campaigns used in peak months.
- Protect top products from stock-outs, as they drive a large share of revenue.
"""
(OUT / "insights.md").write_text(summary)
print(summary)
