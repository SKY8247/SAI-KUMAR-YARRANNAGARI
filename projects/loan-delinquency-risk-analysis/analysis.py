"""Loan Delinquency & Risk Analysis on sample data.
Run: python analysis.py
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE = Path(__file__).parent
OUT = BASE / "output"; OUT.mkdir(exist_ok=True)
df = pd.read_csv(BASE / "data" / "loan_data.csv")

df["delinquent"] = (df["days_past_due"] >= 30).astype(int)
df["risk_segment"] = pd.cut(
    df["credit_score"], bins=[0, 579, 669, 739, 850],
    labels=["High Risk", "Medium Risk", "Low Risk", "Very Low Risk"],
)

overall_rate = df["delinquent"].mean() * 100
by_segment = df.groupby("risk_segment", observed=True)["delinquent"].mean() * 100
by_employment = df.groupby("employment_type")["delinquent"].mean() * 100
by_income = df.groupby("income_band")["delinquent"].mean() * 100

by_segment.plot(kind="bar", title="Delinquency Rate by Credit Risk Segment (%)")
plt.ylabel("Delinquency rate (%)"); plt.tight_layout()
plt.savefig(OUT / "delinquency_by_risk_segment.png"); plt.close()

summary = f"""# Loan Risk Insights (Sample Data)

- **Overall delinquency rate (30+ days past due):** {overall_rate:.1f}%
- **Highest-risk segment:** {by_segment.idxmax()} ({by_segment.max():.1f}%)
- **Lowest-risk segment:** {by_segment.idxmin()} ({by_segment.min():.1f}%)
- **Employment type with highest delinquency:** {by_employment.idxmax()} ({by_employment.max():.1f}%)
- **Income band with highest delinquency:** {by_income.idxmax()} ({by_income.max():.1f}%)

## Business takeaways
- Apply stricter checks and lower limits for high-risk credit segments.
- Send early payment reminders before accounts reach 30 days past due.
- Monitor higher-delinquency employment and income groups more closely.
"""
(OUT / "insights.md").write_text(summary)
print(summary)
