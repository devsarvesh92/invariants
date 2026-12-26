# One invariant, checked in the design and in the code

INV-002: every posted transaction is on exactly one statement.

- `closing_job_before.als`, `closing_job_after.als`: the design in Alloy, before and after the fix.
- `closing_job.py`: a small working job in both designs, plus the invariant as a SQL query.
- `test_closing_job.py`: property-based tests of that job.

Run Alloy (6.2.0, needs Java): `java -jar alloy.jar exec -t text -o out closing_job_before.als`
In the result, SAT on `check` means a counterexample was found; UNSAT means none was found within the limits.

Run the tests: `pip install hypothesis pytest`, then `pytest`.
