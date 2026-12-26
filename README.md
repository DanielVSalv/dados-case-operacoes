# Case de Dados — Operações Comerciais

Projeto analítico ponta a ponta inspirado em decisões de crescimento e operação.

O case estrutura um problema de negócio, gera dados sintéticos de pedidos, candidatos a churn e fraude,
executa análises em Python/SQL e apresenta um dashboard para stakeholders.

## Problemas investigados
- Quais regiões e canais apresentam maior risco de churn?
- Quais pedidos têm maior probabilidade de fraude?
- Como recomendações de ação podem melhorar receita e retenção?

## Executar
```bash
pip install -r requirements.txt
python src/generate_data.py
python src/analysis.py
streamlit run src/dashboard.py
```

O arquivo `sql/analysis.sql` contém consultas para PostgreSQL/SQLite.
