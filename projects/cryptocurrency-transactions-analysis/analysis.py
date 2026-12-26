"""Cryptocurrency Transactions Analysis.

NOTE: data/crypto_transactions.csv is a clearly labelled SAMPLE practice
dataset created for this portfolio project.
Run: python analysis.py
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE = Path(__file__).parent
OUT = BASE / "output"; OUT.mkdir(exist_ok=True)

# Load and clean
df = pd.read_csv(BASE / "data" / "crypto_transactions.csv", parse_dates=["date"])
df = df.drop_duplicates().dropna(subset=["date", "coin", "quantity", "price_usd"])
df["value_usd"] = df["quantity"] * df["price_usd"]
df["month"] = df["date"].dt.to_period("M").astype(str)

# Analysis
by_coin = df.groupby("coin")["value_usd"].sum().sort_values(ascending=False)
coin_share = by_coin / by_coin.sum() * 100
by_type = df.groupby("transaction_type")["value_usd"].sum()
monthly = df.groupby("month")["value_usd"].sum()
top_wallets = df.groupby("wallet_id")["value_usd"].sum().sort_values(ascending=False).head(5)
volatility = (df.groupby("coin")["price_usd"].std() / df.groupby("coin")["price_usd"].mean() * 100).sort_values(ascending=False)

# Charts
by_coin.plot(kind="bar", title="Transaction Value by Coin (USD)")
plt.ylabel("Value (USD)"); plt.tight_layout()
plt.savefig(OUT / "value_by_coin.png"); plt.close()

monthly.plot(kind="line", marker="o", title="Monthly Transaction Value (USD)")
plt.ylabel("Value (USD)"); plt.tight_layout()
plt.savefig(OUT / "monthly_transaction_value.png"); plt.close()

summary = f"""# Crypto Transaction Insights (Sample Practice Data)

- **Transactions analysed:** {len(df)}
- **Total transaction value:** USD {df['value_usd'].sum():,.0f}
- **Average transaction value:** USD {df['value_usd'].mean():,.0f}
- **Highest-value coin:** {by_coin.index[0]} — USD {by_coin.iloc[0]:,.0f} ({coin_share.iloc[0]:.1f}% share)
- **Buy value:** USD {by_type.get('Buy', 0):,.0f}
- **Sell value:** USD {by_type.get('Sell', 0):,.0f}
- **Net flow (Buy - Sell):** USD {by_type.get('Buy', 0) - by_type.get('Sell', 0):,.0f}
- **Most active wallet:** {top_wallets.index[0]} (USD {top_wallets.iloc[0]:,.0f})
- **Most volatile coin (price variation):** {volatility.index[0]} ({volatility.iloc[0]:.1f}%)
- **Total fees paid:** USD {df['fee_usd'].sum():,.0f}
- **Peak month:** {monthly.idxmax()} (USD {monthly.max():,.0f})

## Takeaways
- Transaction value is concentrated in the highest-value coin, so its price moves drive overall value.
- Compare buy vs sell flow monthly to spot accumulation or selling pressure.
- Track high-value wallets and fees to understand cost and activity patterns.
"""
(OUT / "insights.md").write_text(summary)
print(summary)
