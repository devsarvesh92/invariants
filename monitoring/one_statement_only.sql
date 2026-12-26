-- Each row is a purchase that is on more than one statement. No rows means all is well.
SELECT purchase_id, COUNT(*) AS statements
FROM statement_purchase
GROUP BY purchase_id
HAVING COUNT(*) > 1;
