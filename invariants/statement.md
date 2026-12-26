# Statement invariants

## The total on a statement always equals the sum of its purchases

**Why it matters:** if the total is wrong, the customer pays the wrong amount.

**Example:** Asha buys a coffee for ₹200. The total is ₹200. She buys a book for ₹500. The total must now be ₹700.

**The bug:** the book is on the statement, but the total still says ₹200.

**Must not:** add a purchase without updating the total.

```yaml
id: total_adds_up
applies_to:
  - src/statement.py
  - src/database.py
  - src/main.py

design:
  model: invariants/total_adds_up.als

code:
  kept_by: src/statement.py::Statement
  tested_by: tests/test_total_adds_up.py::test_total_adds_up_after_every_purchase

monitoring:
  query: monitoring/total_adds_up.sql
```

## A purchase is never on two statements

**Why it matters:** if it is on two, the same coffee is paid for twice.

**Example:** Asha's coffee is on Asha's statement. It can never be on Ravi's statement too.

**Must not:** save a purchase without its ID, or let the database accept the same ID twice.

```yaml
id: purchase_never_on_two_statements
applies_to:
  - src/database.py

design:
  model: invariants/purchase_never_on_two_statements.als

code:
  kept_by: src/database.py::statement_purchase
  tested_by: tests/test_purchase_never_on_two_statements.py::test_a_purchase_cannot_be_saved_on_a_second_statement

monitoring:
  query: monitoring/purchase_never_on_two_statements.sql
```
