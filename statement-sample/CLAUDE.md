Read `invariants/README.md` before changing code in `billing/`.

- Never break an accepted rule. If a change needs to, stop and ask.
- For a new feature, say which rules it touches and propose any new ones as "Proposed", with file and line as evidence.
- Only a person can move a rule to "Accepted".
- After a change, run `pytest`. If the steps of a flow changed, update its `.als` and run that too.
