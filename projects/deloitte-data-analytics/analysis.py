"""Deloitte Data Analytics Virtual Experience - practice project.

EDA, customer risk profiling and delinquency trend analysis.
NOTE: data/customer_credit_data.csv is a clearly labelled SAMPLE practice
dataset created for this portfolio project. It is not Deloitte client data.
Run: python analysis.py
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE = Path(__file__).parent
OUT = BASE / "output"; OUT.mkdir(exist_ok=True)

# 1) Load and clean
df = pd.read_csv(BASE / "data" / "customer_credit_data.csv", parse_dates=["month"])
df = df.drop_duplicates()
for col in ["age", "income", "credit_limit", "balance", "days_past_due"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")
df = df.dropna(subset=["customer_id", "month", "credit_score"])
df["utilization_pct"] = (df["balance"] / df["credit_limit"] * 100).round(1)
df["delinquent"] = (df["days_past_due"] >= 30).astype(int)

# 2) Customer risk profiling
def risk_profile(row):
    if row["credit_score"] < 600 or row["utilization_pct"] >= 80:
        return "High Risk"
    if row["credit_score"] < 680 or row["utilization_pct"] >= 50:
        return "Medium Risk"
    return "Low Risk"

df["risk_profile"] = df.apply(risk_profile, axis=1)

# 3) Analysis
overall = df["delinquent"].mean() * 100
by_risk = df.groupby("risk_profile")["delinquent"].mean() * 100
by_region = df.groupby("region")["delinquent"].mean() * 100
by_age = df.groupby("age_group")["delinquent"].mean() * 100
trend = df.groupby(df["month"].dt.to_period("M").astype(str))["delinquent"].mean() * 100
exposure = df.groupby("risk_profile")["balance"].sum()

# 4) Charts
by_risk.reindex(["Low Risk", "Medium Risk", "High Risk"]).plot(
    kind="bar", color=["green", "orange", "red"],
    title="Delinquency Rate by Risk Profile (%)")
plt.ylabel("Delinquency rate (%)"); plt.tight_layout()
plt.savefig(OUT / "delinquency_by_risk_profile.png"); plt.close()

trend.plot(kind="line", marker="o", title="Monthly Delinquency Trend (%)")
plt.ylabel("Delinquency rate (%)"); plt.tight_layout()
plt.savefig(OUT / "monthly_delinquency_trend.png"); plt.close()

# 5) Insights report
summary = f"""# Deloitte Project Insights (Sample Practice Data)

- **Customers analysed:** {df['customer_id'].nunique()}
- **Overall delinquency rate (30+ days past due):** {overall:.1f}%
- **High Risk customers:** {(df['risk_profile'] == 'High Risk').sum()} ({by_risk.get('High Risk', 0):.1f}% delinquent)
- **Medium Risk customers:** {(df['risk_profile'] == 'Medium Risk').sum()} ({by_risk.get('Medium Risk', 0):.1f}% delinquent)
- **Low Risk customers:** {(df['risk_profile'] == 'Low Risk').sum()} ({by_risk.get('Low Risk', 0):.1f}% delinquent)
- **Region with highest delinquency:** {by_region.idxmax()} ({by_region.max():.1f}%)
- **Age group with highest delinquency:** {by_age.idxmax()} ({by_age.max():.1f}%)
- **High-risk outstanding balance:** INR {exposure.get('High Risk', 0):,.0f}

## Recommendations
- Reduce credit limits / apply stricter checks for High Risk customers.
- Send payment reminders before accounts reach 30 days past due.
- Offer repayment plans to Medium Risk customers showing early stress.
- Monitor the highest-delinquency region and age group monthly in Power BI.
"""
(OUT / "insights.md").write_text(summary)
df.to_csv(OUT / "customer_risk_profiles.csv", index=False)
print(summary)
