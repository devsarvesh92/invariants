# Don't Assume, Write It Down

Working material for a talk on invariants: rules that must stay true, no matter what else changes.

One example is used throughout: a purchase is **billed once**. It is never on two card statements, and once its month has a statement, it is on exactly one.

| Start here | What it is |
|---|---|
| [write-up.md](write-up.md) | The working draft: the idea, how to find invariants with an LLM, Alloy in simple words, the talk outline, and papers |
| [statement-sample/](statement-sample/README.md) | A tiny card statement service. Run `python demo.py` in that folder to see the bugs and the fix |
| [statement-sample/INVARIANTS.md](statement-sample/INVARIANTS.md) | What an invariant package looks like, how to build one and how to maintain it |

In the catalogs, only `billed-once` is accepted. The other rules are proposals.
