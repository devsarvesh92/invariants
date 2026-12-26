-- INV-001, added after the exercise: a purchase can be on only one statement, ever.
CREATE UNIQUE INDEX one_statement_per_purchase ON statement_line (purchase_id);
