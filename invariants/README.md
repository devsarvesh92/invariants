# Our invariants

Every rule that must stay true. Each has its own file, in a folder for its domain.

## Statement

| ID | The rule |
|---|---|
| [total_adds_up](statement/total_adds_up.md) | The total on a statement always equals the sum of its purchases |
| [purchase_never_on_two_statements](statement/purchase_never_on_two_statements.md) | A purchase is never on two statements |

## What is in each file

The top is for people. The YAML block at the bottom is for people and tools.

| Part | What it says |
|---|---|
| Title | The rule, in one sentence of simple English |
| Why it matters | What goes wrong if it breaks |
| Example | One case with real values |
| `id` | A short name that says the rule. The file, the test and the query use it too |
| `design` | The model that checks the plan. Only for rules that need one |
| `code` | The code that keeps the rule, and the test that checks it |
| `monitoring` | The query that checks the real data |

The last three point to the real files and never copy them. `path::name` means that name inside that file. `tests/test_invariants.py` fails if a reference is broken, or a rule is missing from the list above.

## Where the format comes from

We borrowed ideas that are already in use, and kept only the fields we needed.

| Project | What we took |
|---|---|
| [Omi's invariant registry](https://github.com/BasedHardware/omi/blob/main/product/invariants/README.md), a real product | One file per invariant, one list of them all, and a check that every test a rule names exists |
| [Doorstop](https://github.com/doorstop-dev/doorstop/blob/develop/docs/reference/item.md), for requirements | Text for people and YAML for tools in one Markdown file, named after its ID |
| [tx](https://tx-docs.vercel.app/docs/primitives/invariants), for coding agents | An ID, a rule in plain words and a reference to its test |
| [Open Data Contract Standard](https://github.com/bitol-io/open-data-contract-standard/blob/main/docs/data-quality.md), for data | Start with the rule as text, then add a SQL check |
