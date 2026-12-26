# Invariant catalog

"Found" means the code or database already enforces it. "Guess" means the LLM inferred it, so a person must decide.

| ID | Rule | Source | Evidence | Kind | Status |
|---|---|---|---|---|---|
| [INV-001](INV-001.md) | Every purchase is on exactly one statement | Sarvesh | `billing/closing.py:14-20` has a gap between adding the line and ticking the purchase | Across aggregates | Accepted |
| INV-002 | There is only one statement per month | Found | `billing/schema.sql:12`, UNIQUE | Across statements | Proposed |
| INV-003 | A purchase amount is above zero | Found | `billing/schema.sql:6`, CHECK | One aggregate | Proposed |
| INV-004 | Once a statement is issued, it never changes | Guess | Nothing enforces it. `billing/closing.py:6-8` reopens the same month | One aggregate | **Needs a decision** |
| INV-005 | A purchase is always on the statement of its own month | Guess | `billing/closing.py:11` contradicts it: late purchases go on a later statement | Across aggregates | Proposed: reject |

A rule gets its own `.md`, test and `.sql` once it is accepted, and an `.als` only if its flow is risky.
