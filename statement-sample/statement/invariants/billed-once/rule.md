# billed-once

> **A purchase is never on two statements. Once its month has a statement, it is on exactly one.**

**Status:** accepted by Sarvesh on 2026-12-26 as "every purchase is on exactly one statement". The words about *when* were added afterwards, to make it precise.

**Owner:** not decided yet

## Why it matters

On two statements, the customer pays twice. On none, we never get paid.

## When it must hold

| Half | When | Example |
|---|---|---|
| Never twice | Always, even in the middle of a crash | Coffee is on December's statement, so it can never be on January's |
| Never missed | From the moment its month, or a later month, has a statement | In December, coffee is on no statement yet, and that is fine. Once December's statement exists, coffee must be on one |

Both halves are needed. The first version of the job broke "never twice". The tempting fix, swapping its two writes, broke "never missed" instead. Checking only one half would have let one of them through.

## The bad stories

The closing job saves the statement in one domain and ticks the purchase in another. It can crash in between.

1. **Statement, then tick.** December's statement has coffee, but coffee has no tick. January bills it again.
2. **Tick, then statement.** Coffee has a tick, but it is on no statement. Nobody ever bills it.

## How we keep it

It spans two domains, so no single object can protect it alone. The statement is the truth and the tick only copies it: the job skips purchases that are already on a statement, and ticks only those that are on one.

| Form | File | The question it answers |
|---|---|---|
| Design check | [design.als](design.als) | Can any order of events break the plan? |
| Code | [Statement.issue](../../domain.py) and [CloseMonth](../../close_month.py) | How is it kept day to day? |
| Guard | the unique index in [sqlite.py](../../adapters/sqlite.py) | What stops "never twice" if the code is wrong? |
| Test | [test_billed_once.py](test_billed_once.py) | Does our code keep it? |
| Production check | [check.sql](check.sql) | Is it true in the real data today? |

## What it leans on

- [never-backdated](../../../purchase/invariants/README.md): a purchase cannot slip into a month that already has a statement.
- [only-finished-months](../README.md): no statement is made while purchases can still arrive for that month.

## What it does not promise

- *Which* statement. If December's job never ran, January's statement picks up December's purchases.
- That the amount on the statement is right. That is a separate rule, line-matches-purchase.

## If it breaks (draft, for the owner to confirm)

1. Stop the closing job.
2. Run `check.sql` to list the purchases, and whether each was billed twice or missed.
3. Correct the customers' bills.
4. Find out how it got past the checks, and add that story to the test.
