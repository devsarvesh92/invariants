# Finding the first invariants in a repo: a worked example

A tiny card statement service. Customers buy things, and once a month a closing job puts the purchases on a statement.

**See the problem in ten seconds:** `python demo.py`

## The steps, and what each one gave us

1. **Map the domains.** Two: Purchases (`purchase`) and Statements (`statement`, `statement_line`).
2. **Trace one risky flow.** `python tools/flow_map.py billing` prints what each function reads and writes. The closing job writes to three tables, one after another. A flow with several writes is where to look first.
3. **Collect clues.** The database already insists on one statement per month and amounts above zero.
4. **Propose rules with evidence.** Five, in `invariants/README.md`, each marked "found" or "guess".
5. **A person decides.** INV-001 is accepted. The others are waiting.
6. **Sort them.** INV-001 spans two aggregates, so it needs a guard outside both.
7. **Create the forms.** `INV-001.md`, then `.als`, then the guard, the test and `.sql`.
8. **Repeat** with the next flow.

## What the checks said

| Check | Without the guard | With the guard |
|---|---|---|
| Alloy, on the design | Bad story found | None found |
| Test of that exact story | Coffee billed twice | Billed once |
| Hypothesis, random events | Bug found | None found in 300 tries |

The fix is one line, in `billing/guards.sql`. The Python code did not change.

## What this does not prove

- The bug was put in on purpose for this example, so it does not show that an LLM finds unknown bugs.
- Alloy looked at up to 3 purchases, 3 statements and 10 steps. "None found" is not "impossible".
- Alloy checks a description of the design. If the code differs from the description, it will not notice.
- Two closing jobs running at the same moment were not tested.
- `INV-001.sql` must run right after a closing job. Later on, a purchase that arrived late and is only waiting would show as missing.

## What the LLM got wrong or had to guess

- "Exactly one statement" does not say when. The LLM had to add "a purchase may wait until the job has finished".
- "A purchase is on the statement of its own month" sounds right, but the code disagrees for late purchases.
- "An issued statement never changes" also sounds right, but running December again adds late purchases to it. The code cannot tell a crashed December from a finished one. Only a person can say which behaviour is wanted.
- The flow map shows reads and writes, but not crashes. Asking "what if it stops here?" between two writes was a separate step.

## Run it

- Tests: `pip install -r requirements.txt`, then `pytest`
- Alloy 6.2.0 (needs Java, [download](https://github.com/AlloyTools/org.alloytools.alloy/releases/tag/v6.2.0)): `java -jar org.alloytools.alloy.dist.jar exec -t text -o out invariants/INV-001.als`. On a `check`, SAT means a bad story was found and UNSAT means none was found.
