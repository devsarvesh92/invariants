# The total on a statement always equals the sum of its purchases

**Why it matters:** if the total is wrong, the customer pays the wrong amount.

**Example:** Asha buys a coffee for ₹200 and a book for ₹500, so the total is ₹700. Asha cancels the book. The total must now be ₹200.

## Where it is checked

```yaml
id: total_adds_up

code:
  kept_by: src/statement.py::Statement
  tested_by: tests/test_total_adds_up.py::test_total_adds_up_after_every_entry

monitoring:
  query: monitoring/total_adds_up.sql
```
