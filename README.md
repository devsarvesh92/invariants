# Don't Assume, Write It Down

**An invariant is something that must stay true, no matter what else changes.**

You have a piggy bank and a notebook. The money in the bank must always match the notebook. The amounts change every day. The rule never does.

You already know many invariants:

- A seat is never sold to two people.
- Stock never goes below zero.
- The total on a bill always equals the sum of its items.

The trouble starts when nobody writes them down.

## A small example

The code in `src/` reads a ledger and makes a statement. Asha buys a coffee for ₹200 and a book for ₹500, then cancels the book:

```
$ python src/main.py examples/asha.csv
Statement for asha
  coffee     ₹200
  Total      ₹200
```

The rule is: **the total always equals the sum of the purchases.**

Now break it. In [src/statement.py](src/statement.py), delete the line marked "delete this line", and run it again. The book is gone, but Asha still pays ₹700 for a ₹200 coffee. Two checks catch it:

| Run | It says |
|---|---|
| `pytest` | The total no longer adds up in the code |
| `python monitoring/check.py` | Asha's saved statement is wrong: 700, should be 200 |

You need Python 3.10 or newer, and `pip install -r requirements.txt`.

## What is where

| Folder | What it holds |
|---|---|
| `src/` | The code: read a ledger, make a statement, save it |
| `invariants/` | [The rules](invariants/README.md), one file each, grouped by domain |
| `tests/` | Does our code keep the rules? |
| `monitoring/` | Are the rules true in the saved data? |

## Write your first one

1. **Pick something that would hurt if it went wrong,** such as money, stock or bookings.
2. **Finish this sentence:** "No matter what happens, ..." Use "always" or "never".
3. **Try to break it.** What if someone removes an item, does it twice, or stops halfway?
4. **Ask someone who knows the business** if it is really true.
5. **Write it down.** Copy [total_adds_up.md](invariants/statement/total_adds_up.md), and point it to a test and a monitoring query.

## Choose a check

| Check | The question it answers | Example |
|---|---|---|
| Test | Does our code keep the rule? | [test_total_adds_up.py](tests/test_total_adds_up.py) |
| Monitoring | Is it true in the real data today? | [total_adds_up.sql](monitoring/total_adds_up.sql) |
| Design | Can our plan go wrong, before we build it? | [purchase_never_on_two_statements.als](invariants/statement/purchase_never_on_two_statements.als) |

Start with a test, then add monitoring. Use a design check, here in [Alloy](https://alloytools.org), when the order of events could break the rule.

## Keep it alive

- Change a rule and its checks in the same pull request.
- Run the monitoring check on a schedule, and send an alert when it fails.
- When a rule breaks, add what happened to the test.
- Delete a rule that is no longer true.
- Tell your LLM about it, for example in `CLAUDE.md`: "Read invariants/README.md before changing code. Never break a rule in it. Ask first."

## Run the design check

You need Java and [Alloy 6.2.0](https://github.com/AlloyTools/org.alloytools.alloy/releases/tag/v6.2.0). Open the `.als` file in Alloy and choose Execute. It tries small cases only, so finding nothing is strong evidence, not proof.

---

[notes/write-up.md](notes/write-up.md) is an earlier draft of the talk, with links to papers. It uses a more complicated example.
