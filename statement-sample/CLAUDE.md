Each domain keeps its rules in `<domain>/invariants/README.md`. Read the catalogs before changing code, and see `INVARIANTS.md` for how to add or change a rule.

- Never break an accepted rule. If a change needs to, stop and ask.
- For a new feature, say which rules it touches. Propose new ones as "Proposed", saying when each must hold and what keeps it.
- Only a person can move a rule to "Accepted".
- `domain.py` and the use cases talk to ports only. They never import an adapter or the other domain.
- After a change, run `pytest`. If the steps of a flow changed, update its `design.als` and run that too.
