
-- High leverage risk
SELECT * FROM financial_statements WHERE liabilities/assets > 0.7;

-- Year over year revenue spike
SELECT company, year, revenue,
       revenue - LAG(revenue) OVER (PARTITION BY company ORDER BY year) AS yoy_change
FROM financial_statements;

-- Potential misstatement indicators
SELECT * FROM financial_statements
WHERE expenses < revenue * 0.4;
