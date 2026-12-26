-- Each row is a statement whose total is wrong. No rows means all is well.
SELECT s.id, s.total, COALESCE(SUM(p.amount), 0) AS should_be
FROM statement s
LEFT JOIN statement_purchase p ON p.statement_id = s.id
GROUP BY s.id, s.total
HAVING s.total <> COALESCE(SUM(p.amount), 0);
