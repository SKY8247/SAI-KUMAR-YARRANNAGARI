"""Build a small sample e-commerce database and run the SQL analysis.
Run: python run_queries.py
"""
import sqlite3
from pathlib import Path

BASE = Path(__file__).parent
conn = sqlite3.connect(":memory:")
conn.executescript((BASE / "schema_and_data.sql").read_text())

queries = [q.strip() for q in (BASE / "queries.sql").read_text().split(";") if "SELECT" in q.upper()]
for i, query in enumerate(queries, 1):
    print(f"\n--- Query {i} ---")
    cur = conn.execute(query)
    print(" | ".join(d[0] for d in cur.description))
    for row in cur.fetchall():
        print(" | ".join(str(x) for x in row))
