-- GMV e volume por região
SELECT region, COUNT(*) AS pedidos, ROUND(SUM(gmv), 2) AS gmv
FROM orders
GROUP BY region
ORDER BY gmv DESC;

-- Taxa de sinais de fraude por canal
SELECT channel,
       COUNT(*) AS pedidos,
       ROUND(AVG(fraud) * 100, 2) AS pct_fraude
FROM orders
GROUP BY channel
ORDER BY pct_fraude DESC;

-- Perfis de churn por recência
SELECT
  CASE
    WHEN recency_days <= 30 THEN '0-30 dias'
    WHEN recency_days <= 90 THEN '31-90 dias'
    ELSE '90+ dias'
  END AS faixa_recencia,
  ROUND(AVG(churn) * 100, 2) AS pct_churn
FROM customers
GROUP BY 1
ORDER BY 1;
