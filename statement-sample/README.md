# A tiny card statement service, and the rules it must keep

Customers buy things. After each month ends, a closing job puts that month's purchases on a statement. No interest, fees or refunds.

**See the problem in ten seconds:** `python demo.py`

## Where to look

| | |
|---|---|
| [INVARIANTS.md](INVARIANTS.md) | What an invariant package looks like, how to build one and how to maintain it |
| [statement/invariants/](statement/invariants/README.md) | The rules for statements. Start with [billed-once](statement/invariants/billed-once/rule.md) |
| [purchase/invariants/](purchase/invariants/README.md) | The rules for purchases |
| [statement/close_month.py](statement/close_month.py) | The risky flow |

## How the code is laid out

There are two domains, `purchase/` and `statement/`, with the same shape:

| Part | What it holds |
|---|---|
| `domain.py` | The business objects and the rules one object can keep. No database, no clock |
| `ports.py` | What the domain needs from outside, as interfaces |
| `record_purchase.py`, `close_month.py` | The use cases. They talk only to ports |
| `adapters/` | The real versions: SQLite, and the link from statements to purchases |
| `invariants/` | The domain's rules and their checks |

`app.py` plugs the adapters into the ports. `experiments/` has two broken closing jobs, and an adapter that crashes on purpose. The job itself needs no test hooks, because a crash is just another adapter.

The two domains save separately, as two services would. A flow of separate saves like this is often called a saga, and the gap between the saves is where the bug lives. If your domains share a database, one transaction can close that gap. The rule is still worth writing down.

## What the checks said

| Closing job | Never twice | Never missed |
|---|---|---|
| Statement, then tick | **Broken** | None found |
| Tick, then statement | None found | **Broken** |
| Final | None found | None found |

Alloy gave all six answers on the design. On the real code, the tests replay both bad stories, find them again from random events, and find nothing wrong with the final job in 300 random runs.

## What this does not prove

- The bugs were put in on purpose for this example.
- Alloy looked at up to 3 purchases, 3 months and 10 steps. "None found" is not "impossible".
- Alloy checks a description of the design. If the code differs from it, Alloy will not notice.
- Two closing jobs running at the same moment were not tested. The unique index would still refuse a second bill.
- A purchase dated just before midnight but saved after the job has read its list would be missed. `check.sql` would report it.

## Run it

- Tests: `pip install -r requirements.txt`, then `pytest`
- What each function reads, writes and calls: `python tools/flow_map.py purchase statement`
- Alloy 6.2.0 (needs Java, [download](https://github.com/AlloyTools/org.alloytools.alloy/releases/tag/v6.2.0)): `java -jar org.alloytools.alloy.dist.jar exec -t text -o out statement/invariants/billed-once/design.als`. On a `check`, SAT means a bad story was found and UNSAT means none was found.
