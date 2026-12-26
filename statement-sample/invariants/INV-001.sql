-- INV-001: every purchase is on exactly one statement.
-- Run right after a closing job finishes. Each row returned is a broken purchase.
-- No rows means healthy.
SELECT p.id, p.item, p.amount,
       COUNT(l.statement_id) AS statements,
       CASE WHEN COUNT(l.statement_id) = 0 THEN 'missing' ELSE 'billed twice' END AS problem
FROM purchase p
LEFT JOIN statement_line l ON l.purchase_id = p.id
WHERE p.month <= (SELECT MAX(month) FROM statement)   -- later months are not due yet
GROUP BY p.id, p.item, p.amount
HAVING COUNT(l.statement_id) <> 1
