# Don't Assume, Write It Down

**An invariant is something that must stay true, no matter what else changes.**

You have a piggy bank and a notebook. The money in the bank must always match the notebook. The amounts change every day. The rule never does.

You already know many invariants:

- A seat is never sold to two people.
- Stock never goes below zero.
- The total on a bill always equals the sum of its items.

The trouble starts when nobody writes them down.

## A small example

A statement has a coffee for ₹200 and a book for ₹500, so its total is ₹700. Someone removes the book and forgets to update the total. The customer still pays ₹700 for a ₹200 coffee.

The rule was: **the total always equals the sum of the purchases.**

See it for yourself:

1. Run `pip install pytest`, then `python -m pytest`. It passes.
2. In [statement.py](statement.py), delete the last line. That is the bug.
3. Run it again. The test fails.

## Write your first one

1. **Pick something that would hurt if it went wrong,** such as money, stock or bookings.
2. **Finish this sentence:** "No matter what happens, ..." Use "always" or "never".
3. **Try to break it.** What if someone removes an item, does it twice, or stops halfway?
4. **Ask someone who knows the business** if it is really true.
5. **Add it to [INVARIANTS.md](INVARIANTS.md)** and link one check. One is enough to start.

## Choose a check

| Where | The question it answers | Example |
|---|---|---|
| `tests/` | Does our code keep the rule? | [test_total_adds_up.py](tests/test_total_adds_up.py) |
| `monitoring/` | Is it true in the real data today? | [total_adds_up.sql](monitoring/total_adds_up.sql) |
| `design/` | Can our plan go wrong, before we build it? | [one_statement_only.als](design/one_statement_only.als) |

You rarely need all three. A test is a good first check. Use a design check, here in [Alloy](https://alloytools.org), when the order of events could break the rule.

## Keep it alive

- Change a rule and its checks in the same pull request.
- Run the monitoring query on a schedule. Any row it returns is a problem.
- When a rule breaks, add what happened to the test.
- Delete a rule that is no longer true.
- Tell your LLM about it, for example in `CLAUDE.md`: "Read INVARIANTS.md before changing code. Never break a rule in it. Ask first."

## Run the design check

You need Java and [Alloy 6.2.0](https://github.com/AlloyTools/org.alloytools.alloy/releases/tag/v6.2.0). Open the `.als` file in Alloy and choose Execute. It tries small cases only, so finding nothing is strong evidence, not proof.

---

[notes/write-up.md](notes/write-up.md) is an earlier draft of the talk, with links to papers. It uses a more complicated example.
