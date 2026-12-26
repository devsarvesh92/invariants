# Don’t Assume, Write It Down: working draft

2026-12-26 · Sarvesh

## The idea

**An invariant is something that must stay true, no matter what else changes.**

You have a piggy bank and a notebook. The money in the piggy bank must always match the notebook. The amounts change every day, but that rule never does.

If you never tell your brother the rule, he takes some money and doesn’t write it down. Software has the same problem: a new developer, or an LLM, can break a rule that nobody wrote down.

### The one example for the talk

**Rule: a purchase is never on two card statements. Once its month has a statement, it is on exactly one.**

1. You buy a coffee in December.
2. The December job puts the coffee on your statement.
3. The job crashes before it ticks the coffee off as billed.
4. The January job sees no tick, so it bills the coffee again.

You pay twice for one coffee. No single line of code looks wrong. The rule was simply never written down, so nobody checked it.

## How to find your invariants with an LLM

**The LLM suggests rules and shows evidence. A person decides which ones are true.** Start with one risky flow, not the whole system.

1. **Split the system into domains.** Ask the LLM to list them from the code and tables. *Example: Purchases and Statements.*
2. **Pick one risky flow and trace it.** List every place it saves data. A flow that saves in several steps is a good place to start. *Example: the monthly closing job.*
3. **Collect clues.** Look at database constraints, `if` checks, tests, past incidents and support tickets.
4. **Ask “what if it stops here?”** Do this between every two saves. Also ask what happens if it runs twice. *Example: it stops after adding the coffee, but before ticking it off.*
5. **Let the LLM propose 3 to 5 rules.** Each needs a file and line as evidence, and a label: **found** (the code already enforces it) or **guess**.
6. **Decide.** Someone who knows the business accepts, rejects or rewrites each rule. This is the most important step.
7. **Write down each accepted rule** using the template below.
8. **Turn the rule into checks.** Then break the code on purpose, to see that the check really fails.

Repeat with the next flow. For each new feature, ask one question: does this add, change or break a rule?

### A prompt to start with

This wording is a starting point and hasn’t been tried on a real codebase yet.

```text
Read the code for <flow>. Do not change anything.
1. List every place this flow saves data, in order.
2. Between each two saves, tell me what happens if it stops there
   and runs again.
3. Propose 3 to 5 rules that must always be true.
   Write each as one sentence with "always", "never" or "exactly one".
4. For each rule, give the file and line that is your evidence, and
   label it "found" (already enforced) or "guess".
5. List the questions only a person who knows the business can answer.
Mark every rule "Proposed". Only a person can accept one.
```

### The template

| Field | Example |
|---|---|
| ID | billed-once |
| Rule | A purchase is never on two statements. Once its month has a statement, it is on exactly one |
| When it must hold | Never on two: always. Never missing: once its month, or a later one, has a statement |
| Bad story | The job crashes before the tick, so January bills the coffee again |
| Owner | The team that gets the alert |
| If it breaks | Stop the job, list the affected purchases, correct the bills |

### One rule, many forms

| Stage | Form | Question it answers |
|---|---|---|
| Design | Alloy model, only for risky flows | Can our plan go wrong? |
| Database | A unique constraint | Can bad data be saved? |
| Tests | The crash story, plus random events | Does our code keep the rule? |
| Code review | `CLAUDE.md` tells the LLM to read the rules first | Does this change break a rule? |
| Production | A query that should return nothing | Is the rule true today? |

### What happened when we tried it

On a tiny sample service, the LLM proposed five rules: one that Sarvesh had given, two found in the database and two guesses. The code already contradicted one of the guesses. Without the fix, coffee was on both statements. With a one-line database constraint, it was on one.

The bug was planted for this exercise. It shows how the steps work, not that an LLM will find unknown bugs.

## Alloy in simple words

**Alloy is a tool that looks for holes in your plan before you build it.** It never reads your code. An `.als` file is just the text file where you describe the plan.

Think of a board game. You tell Alloy three things:

- **The pieces:** purchases and statements.
- **The moves:** put a purchase on a statement, tick it off, crash.
- **What must never happen:** one purchase on two statements.

Alloy then searches the possible orders of moves for one that breaks the rule. In our example it found: put the coffee on a statement, crash, put the coffee on another statement.

The obvious fix, swapping the two saves, made a different mistake: after a crash, the coffee was never billed. The final design trusts the statement and skips purchases that are already on one. Alloy found no bad story in it.

**When to use it:** when crashes, retries or timing could break the rule. For a simple rule like “an amount is above zero”, a database check is enough.

**What it can’t tell you**

- It only tries small cases. Ours had up to 3 purchases, 3 months and 10 steps, so “none found” is strong evidence, not proof.
- It checks the plan. If the code is different from the plan, Alloy won’t notice, so you still need tests and a production check.

## If it is so simple, why isn’t everyone doing it?

Many teams already do part of it. A unique constraint or an `assert` is an invariant. What seems rare is writing the rules down in one place and reusing them. These reasons are our view, except where a study is linked.

- **Finding the rule is the hard part.** In [interviews with 30 users of property-based testing](https://cis.upenn.edu/~bcpierce/papers/icse24-pbt-in-practice), 16 said that working out what to test slowed them down.
- **“Everyone knows that.”** The rule lives in one person’s head until they leave.
- **The benefit is invisible.** Nobody notices the bug that didn’t happen.
- **It sounds academic.** But one sentence and one query is enough to start.
- **Documents go stale.** A rule stays trusted only if something checks it.

**Why now?** An LLM can draft the rules, tests and queries, which makes starting cheaper. It also can’t be expected to follow a rule that nobody wrote down.

## Narrowing the talk

**Proposed message: write one rule down, then let people, machines and LLMs all use it.** The audience should leave able to write their first invariant.

| Part | What the audience sees |
|---|---|
| 1. Why it matters | The piggy bank, then the coffee billed twice |
| 2. Write your first one | One sentence, the template, and how an LLM can propose rules |
| 3. Where to use it | The same rule in design, database, tests, code review and production |
| 4. Start on Monday | Why people don’t do it, then one flow, three rules and one check |

**Keep small**

- **DDD:** one slide. A rule inside one aggregate is protected when you save it. A rule across aggregates, like ours, needs a guard outside them, and often a saga.
- **Alloy:** one short demo, before and after the fix. No syntax lesson.

**Leave out, and link instead**

- TLA+, P, Dafny and OCL
- The closing balance formula, interest and fees
- A tour of the papers

This still covers what the abstract promises: a catalog, aggregates and sagas, a card statement service, and a template.

**Still to decide**

- [ ] How long is the talk?
- [ ] Show Alloy live, or as screenshots?
- [ ] Is there a real story to open with, about a rule nobody wrote down?

## Papers and links

**Start with the first three.**

| Read | What it gives you |
|---|---|
| [Vernon, Effective Aggregate Design, Part I](https://dddcommunity.org/wp-content/uploads/files/pdf_articles/Vernon_2011_1.pdf) (2011) | What an invariant is, and how it shapes aggregates |
| [How Amazon Web Services Uses Formal Methods](https://6826.csail.mit.edu/2019/papers/formal-methods-amazon.pdf) (2015) | Start from “what needs to go right?” |
| [Endres et al., nl2postcond](https://arxiv.org/abs/2310.01831v2) (2023) | LLMs turning plain English into checks. They caught 64 of 525 real bugs |
| [Hughes, How to Specify It!](https://research.chalmers.se/publication/517894/file/517894_Fulltext.pdf) | How to write good properties, and why invariants alone are not enough |
| [Alloy, a language and tool for software design](https://groups.csail.mit.edu/sdg/pubs/2019/alloy-cacm-18-feb-22-2019.pdf) (2019) | How Alloy works, with real uses |
| [Garcia-Molina and Salem, Sagas](https://www.cs.princeton.edu/research/techreps/598) (1987) | Splitting one long transaction into small ones |
| [Amazon S3, lightweight formal methods](https://jamesbornholt.com/papers/shardstore-sosp21.pdf) (2021) | Random operations and pretend crashes in tests |
| [Stripe, Ledger](https://stripe.dev/blog/ledger-stripe-system-for-tracking-and-validating-money-movement) (blog post) | Watching rules in production: accounts that should return to zero |
| [Shukla et al., Spec-Driven PBT](https://arxiv.org/abs/2611.15920v2) (2026, new preprint) | An LLM agent that derives invariants from a spec |

The evidence for writing rules down and checking them is good in cloud systems and libraries. The evidence for using them to guide LLMs is new and still thin.
