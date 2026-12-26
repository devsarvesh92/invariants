# Our invariants

Every rule that must stay true, in one file per domain.

| Domain | Rules |
|---|---|
| [Statement](statement.md) | The total always equals the sum of its purchases. A purchase is never on two statements |

## How a rule is written

The text is for people. The YAML block below it is for people and tools.

| Part | What it says |
|---|---|
| Heading | The rule, in one sentence of simple English |
| Why it matters | What goes wrong if it breaks |
| Example | One case with real values |
| Must not | The mistake that would break it |
| `id` | A short name that says the rule. The test and the query use it too |
| `applies_to` | The files where a change could break the rule |
| `design` | The model that checks the plan. Only for rules that need one |
| `code` | The code that keeps the rule, and the test that checks it |
| `monitoring` | The query that checks the real data |

The block points to the real files and never copies them. `path::name` means that name inside that file. `tests/test_invariants.py` fails if a reference is broken.

## Where the format comes from

We borrowed ideas that are already in use, and kept only the fields we needed.

| Project | What we took |
|---|---|
| [Omi's invariant registry](https://github.com/BasedHardware/omi/blob/main/product/invariants/README.md), a real product | Files with plain names, a "must not" part, the files a rule applies to, and a check that every test a rule names exists |
| [Doorstop](https://github.com/doorstop-dev/doorstop/blob/develop/docs/reference/item.md), for requirements | Text and YAML together in one Markdown file |
| [tx](https://tx-docs.vercel.app/docs/primitives/invariants), for coding agents | An ID, a rule in plain words and a reference to its test |
| [Open Data Contract Standard](https://github.com/bitol-io/open-data-contract-standard/blob/main/docs/data-quality.md), for data | Start with the rule as text, then add a SQL check |
