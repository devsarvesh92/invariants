# Don't Assume, Write It Down

Working material for a talk on invariants: rules that must stay true, no matter what else changes.

The one example used throughout is **"every purchase is on exactly one card statement"**.

| Start here | What it is |
|---|---|
| [write-up.md](write-up.md) | The working draft: the idea, how to find invariants with an LLM, Alloy in simple words, the talk outline, and papers |
| [statement-sample/](statement-sample/README.md) | A tiny card statement service with an [invariant catalog](statement-sample/invariants/README.md). Run `python demo.py` in that folder to see the bug and the fix |
| [pipeline-demo/](pipeline-demo/README.md) | An earlier, smaller demo of the same rule in Alloy and property-based tests |

The two folders number their rules separately. The rule called INV-001 in `statement-sample` is called INV-002 in `pipeline-demo`.

In the catalog, only INV-001 is accepted. INV-002 to INV-005 are proposals waiting for a decision.
