# A purchase is never on two statements

**Why it matters:** if it is on two, the same coffee is paid for twice.

**Example:** Asha's coffee is on Asha's statement. It can never be on Ravi's statement too.

## Where it is checked

```yaml
id: purchase_never_on_two_statements

design:
  model: invariants/statement/purchase_never_on_two_statements.als

code:
  kept_by: src/database.py::statement_purchase
  tested_by: tests/test_purchase_never_on_two_statements.py::test_a_purchase_cannot_be_saved_on_a_second_statement

monitoring:
  query: monitoring/purchase_never_on_two_statements.sql
```
