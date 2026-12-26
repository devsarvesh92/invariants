# Our invariants

Every rule that must stay true, in one place. Each one links to whatever checks it.

## Statement

| Name | The rule | Why it matters | Checked by |
|---|---|---|---|
| total-adds-up | The total on a statement always equals the sum of its purchases | The customer pays the wrong amount | [test](../tests/test_total_adds_up.py), [monitoring](../monitoring/total_adds_up.sql) |
| one-statement-only | A purchase is never on two statements | The same purchase is paid for twice | [design](one_statement_only.als), [database](../src/database.py), [test](../tests/test_one_statement_only.py) |

<!-- Add a heading for each part of your system, such as "## Payments". -->
