from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data"
OUT.mkdir(exist_ok=True)
rng = np.random.default_rng(42)
n = 5000

regions = np.array(["Norte", "Nordeste", "Centro-Oeste", "Sudeste", "Sul"])
channels = np.array(["App", "Web", "Loja", "Marketplace"])
orders = pd.DataFrame({
    "order_id": np.arange(1, n + 1),
    "customer_id": rng.integers(1, 1801, n),
    "region": rng.choice(regions, n),
    "channel": rng.choice(channels, n, p=[0.35, 0.25, 0.25, 0.15]),
    "gmv": np.round(rng.gamma(2.2, 180, n), 2),
    "discount_pct": np.round(rng.beta(2, 8, n), 3),
    "refund": rng.binomial(1, 0.07, n),
})
orders["fraud_score"] = (
    0.15 * (orders["discount_pct"] > .25)
    + 0.12 * (orders["gmv"] > 500)
    + 0.08 * (orders["channel"] == "Marketplace")
    + rng.normal(0, .04, n)
).clip(0, 1)
orders["fraud"] = (orders["fraud_score"] > .27).astype(int)
orders.to_csv(OUT / "orders.csv", index=False)

customers = pd.DataFrame({
    "customer_id": np.arange(1, 1801),
    "tenure_months": rng.integers(1, 48, 1800),
    "tickets": rng.poisson(1.2, 1800),
    "recency_days": rng.integers(1, 180, 1800),
})
customers["churn"] = (
    (customers["recency_days"] > 90).astype(int)
    + (customers["tickets"] > 2).astype(int)
    + (rng.random(1800) < .12).astype(int)
).clip(0, 1)
customers.to_csv(OUT / "customers.csv", index=False)
print(f"Gerados {len(orders)} pedidos e {len(customers)} clientes em {OUT}")
