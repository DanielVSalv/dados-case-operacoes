import pandas as pd
import plotly.express as px
import streamlit as st
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
orders = pd.read_csv(ROOT / "data" / "orders.csv")
customers = pd.read_csv(ROOT / "data" / "customers.csv")

st.set_page_config(page_title="Case de Dados", layout="wide")
st.title("Operações Comerciais — Painel Executivo")
st.caption("Dados sintéticos para análise exploratória e priorização.")

c1, c2, c3 = st.columns(3)
c1.metric("GMV", f"R$ {orders['gmv'].sum():,.0f}")
c2.metric("Pedidos", f"{len(orders):,}")
c3.metric("Taxa de churn", f"{customers['churn'].mean():.1%}")

region = orders.groupby("region", as_index=False)["gmv"].sum()
st.plotly_chart(px.bar(region, x="region", y="gmv", title="GMV por região"), use_container_width=True)

fraud = orders.groupby("channel", as_index=False)["fraud"].mean()
st.plotly_chart(px.bar(fraud, x="channel", y="fraud", title="Proporção de sinais de fraude por canal"), use_container_width=True)

st.subheader("Hipóteses e próximos passos")
st.markdown("""
- **Churn:** priorizar clientes com mais de 90 dias sem compra e alto volume de tickets.
- **Fraude:** revisar pedidos Marketplace com desconto elevado e GMV alto.
- **Crescimento:** comparar canais e regiões com maior GMV para alocação comercial.
""")
