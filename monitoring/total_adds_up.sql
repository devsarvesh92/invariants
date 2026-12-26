-- Each row is a statement whose total is wrong. No rows means all is well.
SELECT s.customer, s.total, COALESCE(SUM(p.amount), 0) AS should_be
FROM statement s
LEFT JOIN statement_purchase p ON p.customer = s.customer
GROUP BY s.customer, s.total
HAVING s.total <> COALESCE(SUM(p.amount), 0);
