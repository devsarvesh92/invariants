# Statement invariants

| Name | Rule | When it must hold | Kept by | Status |
|---|---|---|---|---|
| [billed-once](billed-once/rule.md) | A purchase is never on two statements. Once its month has a statement, it is on exactly one | Never twice: always. Never missed: once that month, or a later one, has a statement | `CloseMonth`, `Statement.issue` and a unique index | **Accepted** |
| one-per-month | A month has at most one statement | Always | Primary key on `statement` | Proposed |
| only-finished-months | A statement is made only after its month is over | When the statement is made | `Statement.issue` | Proposed |
| line-matches-purchase | A line shows the same item and amount as its purchase | Always | Copied from the purchase. Nothing checks it afterwards | Proposed |
| never-changes | Once made, a statement never changes | Always | There is no code to change one, but the database would allow it | **Needs a decision** |
