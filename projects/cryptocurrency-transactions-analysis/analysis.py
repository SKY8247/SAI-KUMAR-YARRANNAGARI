"""Cryptocurrency Transactions Analysis on sample data.
Run: python analysis.py
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE = Path(__file__).parent
OUT = BASE / "output"; OUT.mkdir(exist_ok=True)
df = pd.read_csv(BASE / "data" / "crypto_transactions.csv", parse_dates=["date"])
df = df.drop_duplicates().dropna()
df["value_usd"] = df["quantity"] * df["price_usd"]

by_coin = df.groupby("coin")["value_usd"].sum().sort_values(ascending=False)
by_type = df.groupby("transaction_type")["value_usd"].sum()
daily = df.groupby("date")["value_usd"].sum()

daily.plot(title="Daily Transaction Value (USD)")
plt.ylabel("Value (USD)"); plt.tight_layout()
plt.savefig(OUT / "daily_transaction_value.png"); plt.close()

summary = f"""# Crypto Transaction Insights (Sample Data)

- **Total transaction value:** USD {df['value_usd'].sum():,.0f}
- **Number of transactions:** {len(df)}
- **Highest-value coin:** {by_coin.index[0]} (USD {by_coin.iloc[0]:,.0f})
- **Buy value:** USD {by_type.get('Buy', 0):,.0f}
- **Sell value:** USD {by_type.get('Sell', 0):,.0f}
"""
(OUT / "insights.md").write_text(summary)
print(summary)
