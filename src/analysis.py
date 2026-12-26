from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
orders = pd.read_csv(ROOT / "data" / "orders.csv")
customers = pd.read_csv(ROOT / "data" / "customers.csv")

print("=== Visão de negócio ===")
print(f"GMV: R$ {orders['gmv'].sum():,.2f}")
print(f"Pedidos com sinal de fraude: {orders['fraud'].sum()} ({orders['fraud'].mean():.1%})")
print(f"Taxa de churn: {customers['churn'].mean():.1%}")
print("\nGMV por região:")
print(orders.groupby("region")["gmv"].agg(["count", "sum"]).sort_values("sum", ascending=False).to_string())
print("\nChurn por faixa de inatividade:")
customers["faixa_recencia"] = pd.cut(customers["recency_days"], [0, 30, 90, 180], labels=["0-30", "31-90", "91-180"])
print(customers.groupby("faixa_recencia", observed=True)["churn"].mean().to_string())
