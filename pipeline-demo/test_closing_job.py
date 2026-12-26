"""Hypothesis invents sequences of purchases, job runs and crashes.
After every step it checks the invariant."""
import pytest
from hypothesis import settings, strategies as st
from hypothesis.stateful import RuleBasedStateMachine, invariant, rule, run_state_machine_as_test

from closing_job import BILLED_TWICE, NOT_BILLED_ONCE, Crash, new_db, run_closing_job


class ClosingJob(RuleBasedStateMachine):
    fixed = True

    def __init__(self):
        super().__init__()
        self.db = new_db(self.fixed)

    @rule()
    def customer_buys_something(self):
        self.db.execute("INSERT INTO txn DEFAULT VALUES")

    @rule(writes=st.integers(0, 10))
    def job_runs_but_may_crash(self, writes):
        try:
            run_closing_job(self.db, self.fixed, crash_after=writes)
        except Crash:
            pass

    @rule()
    def job_finishes(self):
        run_closing_job(self.db, self.fixed)
        assert self.db.execute(NOT_BILLED_ONCE).fetchall() == []

    @invariant()
    def never_billed_twice(self):
        assert self.db.execute(BILLED_TWICE).fetchall() == []


class OriginalClosingJob(ClosingJob):
    fixed = False


def test_fixed_design_keeps_the_invariant():
    run_state_machine_as_test(ClosingJob, settings=settings(max_examples=500, deadline=None))


def test_original_design_breaks_the_invariant():
    with pytest.raises(AssertionError):
        run_state_machine_as_test(OriginalClosingJob, settings=settings(deadline=None, database=None, report_multiple_bugs=False))
