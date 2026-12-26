# The invariant package

An invariant is a rule that must stay true, no matter what else changes. Each domain keeps its own rules, next to its code:

```
statement/
  domain.py
  close_month.py
  invariants/
    README.md              the catalog: every rule of this domain, one row each
    billed-once/           one folder per accepted rule that needs more than one check
      rule.md              in words: what, when, why, and what to do if it breaks
      design.als           checks the plan
      test_billed_once.py  checks the code
      check.sql            checks the real data
```

A rule is named after what it says, so `statement/billed-once` means the same thing in a review, a test, a comment and an alert.

## Build one

1. **Pick one flow where a mistake costs money.** Look first for a flow that saves in more than one place.
2. **Say the rule in one sentence,** in words the business uses.
3. **Ask when.** Is it true always, or only after something has happened? Most first drafts are wrong here. "Every purchase is on exactly one statement" is false for a coffee bought this morning.
4. **Ask for the opposite mistake.** If the rule stops "twice", what stops "never"?
5. **Tell one bad story.** Stop the flow halfway, run it twice, or let something arrive late.
6. **Ask who can keep it,** using the table below.
7. **Get a person to accept it.** Until then it is only "Proposed".

| The rule is about | Example | Keep it in | Usually enough |
|---|---|---|---|
| One object | A purchase costs more than zero | The object itself | A row in the catalog and a small test |
| Many objects of one kind | One statement per month | The database | A row in the catalog and a small test |
| Two domains | billed-once | The flow between them, plus a guard | Its own folder, with a test and a production check. Add Alloy if the order of events can break it |

## Maintain it

- **A change to a flow starts at the catalog.** Say in the pull request which rules it touches.
- **A rule and its checks change together,** in one pull request. That is why they share a folder.
- **Run `check.sql` on a schedule** against the real data, and alert the owner on any row. A test covers the code you have. This covers everything else, such as manual fixes.
- **When it breaks in production,** add that story to the test before fixing it.
- **When the business changes its mind,** change the sentence first, then the checks. If a rule is no longer true, delete it.
- `tests/test_catalog.py` fails if an accepted rule is missing its folder or a check, or a folder is missing from the catalog.

## Copy this to start a rule

```markdown
# name-that-says-the-rule

> **One sentence.**

**Status:** proposed | accepted by ... on ...
**Owner:** who gets the alert

## Why it matters
## When it must hold
## The bad story
## How we keep it
## What it does not promise
## If it breaks
```
