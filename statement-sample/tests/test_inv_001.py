"""INV-001: every purchase is on exactly one statement.

The tests use invariants/INV-001.sql, the same query meant for production.
"""
from pathlib import Path

import pytest
from hypothesis import settings, strategies as st
from hypothesis.stateful import RuleBasedStateMachine, invariant, rule, run_state_machine_as_test

from billing.closing import close_month
from billing.db import open_db
from billing.purchases import record_purchase

QUERY = (Path(__file__).parent.parent / "invariants" / "INV-001.sql").read_text()


class Crash(Exception):
    pass


def crash_after(writes):
    """Let the job make this many writes, then kill it."""
    left = writes

    def hook():
        nonlocal left
        left -= 1
        if left == 0:
            raise Crash

    return hook


def broken(db):
    return db.execute(QUERY).fetchall()


def december_crashes_then_january_runs(db):
    """The bad story Alloy found: on a statement, crash before the tick, picked up again."""
    record_purchase(db, "coffee", 5, "2026-12")
    with pytest.raises(Crash):
        close_month(db, "2026-12", crash_after(2))  # statement opened, coffee added, dies
    close_month(db, "2027-01")


def test_without_the_guard_coffee_is_billed_twice():
    db = open_db(guards=False)
    december_crashes_then_january_runs(db)
    assert broken(db) == [(1, "coffee", 5, 2, "billed twice")]


def test_with_the_guard_coffee_is_billed_once():
    db = open_db()
    december_crashes_then_january_runs(db)
    assert broken(db) == []


def test_the_query_also_notices_a_missing_purchase():
    db = open_db()
    close_month(db, "2026-12")
    record_purchase(db, "book", 9, "2026-12")
    assert broken(db) == [(1, "book", 9, 0, "missing")]


class CardLife(RuleBasedStateMachine):
    """Hypothesis invents purchases, closings and crashes in any order."""

    guards = True

    def __init__(self):
        super().__init__()
        self.db = open_db(self.guards)
        self.month = 1

    def now(self):
        return f"2026-{self.month:02}"

    @rule()
    def buy(self):
        record_purchase(self.db, "coffee", 5, self.now())

    @rule(writes=st.integers(1, 10))
    def closing_may_crash(self, writes):
        try:
            close_month(self.db, self.now(), crash_after(writes))
        except Crash:
            pass

    @rule()
    def closing_finishes(self):
        close_month(self.db, self.now())
        assert broken(self.db) == []

    @rule()
    def next_month(self):
        self.month = min(self.month + 1, 12)

    @invariant()
    def never_billed_twice(self):
        """Between closings a purchase may be waiting, but never billed twice."""
        assert {row[-1] for row in broken(self.db)} <= {"missing"}


class CardLifeWithoutGuard(CardLife):
    guards = False


def test_any_order_of_events_with_the_guard():
    run_state_machine_as_test(CardLife, settings=settings(max_examples=300, deadline=None))


def test_hypothesis_finds_the_bug_without_the_guard():
    with pytest.raises(AssertionError):
        run_state_machine_as_test(
            CardLifeWithoutGuard,
            settings=settings(max_examples=500, deadline=None, database=None, report_multiple_bugs=False),
        )
