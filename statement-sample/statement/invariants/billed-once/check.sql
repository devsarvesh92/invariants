-- statement/billed-once, as a question to the real data.
-- Safe to run at any time. Each row is a purchase that breaks the rule. No rows means healthy.
SELECT p.id, p.item, COUNT(l.purchase_id) AS statements,
       CASE WHEN COUNT(l.purchase_id) > 1 THEN 'billed twice' ELSE 'missing' END AS problem
FROM purchase p
LEFT JOIN statement_line l ON l.purchase_id = p.id
GROUP BY p.id, p.item, p.posted_on
HAVING COUNT(l.purchase_id) > 1                                   -- never twice: always
    OR (COUNT(l.purchase_id) = 0                                  -- never missed: once its month,
        AND substr(p.posted_on, 1, 7) <= (SELECT MAX(month) FROM statement))  -- or a later one, has a statement
ORDER BY p.id
