"""statement/billed-once, checked on the real code with the production query."""
from datetime import date

import pytest
from hypothesis import settings, strategies as st
from hypothesis.stateful import RuleBasedStateMachine, invariant, rule, run_state_machine_as_test

from experiments.broken_designs import StatementThenTick, TickThenStatement
from experiments.crash import Crash, dies_before_saving_the_statement, dies_before_ticking
from experiments.scenario import (
    DECEMBER, JANUARY, broken_purchases, december_crashes_then_january_runs, new_app,
)
from statement.close_month import CloseMonth
from statement.domain import Line, Month, Statement
from statement.ports import PurchaseAlreadyOnAStatement

CRASHES = [dies_before_saving_the_statement, dies_before_ticking]


# The two bad stories, and the final job surviving both

def test_statement_then_tick_bills_coffee_twice():
    app = december_crashes_then_january_runs(StatementThenTick, dies_before_ticking)
    assert broken_purchases(app) == [(1, "coffee", 2, "billed twice")]


def test_tick_then_statement_never_bills_coffee():
    app = december_crashes_then_january_runs(TickThenStatement, dies_before_saving_the_statement)
    assert broken_purchases(app) == [(1, "coffee", 0, "missing")]


@pytest.mark.parametrize("crash", CRASHES)
def test_the_final_job_survives_either_crash(crash):
    app = december_crashes_then_january_runs(CloseMonth, crash)
    assert broken_purchases(app) == []


# When the rule applies

def test_a_purchase_may_wait_until_its_month_has_a_statement():
    app = new_app(CloseMonth, today=date(2026, 12, 5))
    app.record_purchase("coffee", 5)
    assert broken_purchases(app) == []


def test_a_backdated_purchase_shows_up_as_missing():
    """Skip the clock and write straight to the table, as a manual fix might."""
    app = new_app(CloseMonth, today=date(2027, 1, 1))
    app.close_month(DECEMBER)
    app.db.execute("INSERT INTO purchase (item, amount, posted_on) VALUES ('tea', 3, '2026-12-31')")
    assert broken_purchases(app) == [(1, "tea", 0, "missing")]


def test_the_database_refuses_a_second_statement_even_if_the_code_is_wrong():
    app = new_app(CloseMonth, today=date(2027, 2, 1))
    coffee = Line(1, "coffee", 5)
    app.statements.add(Statement(DECEMBER, (coffee,)))
    with pytest.raises(PurchaseAlreadyOnAStatement):
        app.statements.add(Statement(JANUARY, (coffee,)))
    assert not app.statements.exists(JANUARY)  # all or nothing


# Any order of purchases, closings and crashes

class CardLife(RuleBasedStateMachine):
    design = CloseMonth

    def __init__(self):
        super().__init__()
        self.app = new_app(self.design, today=date(2026, 1, 15))

    @rule()
    def buy(self):
        self.app.record_purchase("coffee", 5)

    @rule()
    def month_ends(self):
        today = self.app.clock.today
        self.app.clock.today = date(today.year + today.month // 12, today.month % 12 + 1, 15)

    @rule(months_ago=st.integers(1, 3), crash=st.sampled_from([None, *CRASHES]))
    def close_a_finished_month(self, months_ago, crash):
        today = self.app.clock.today
        years, month = divmod(today.year * 12 + today.month - 1 - months_ago, 12)
        job = crash(self.app.close_month) if crash else self.app.close_month
        try:
            job(Month(years, month + 1))
        except Crash:
            pass

    @invariant()
    def billed_once(self):
        assert broken_purchases(self.app) == []


def test_final_job_in_any_order_of_events():
    run_state_machine_as_test(CardLife, settings=settings(max_examples=300, deadline=None))


@pytest.mark.parametrize("broken, problem", [
    (StatementThenTick, "billed twice"), (TickThenStatement, "missing"),
])
def test_random_events_find_the_bug_in_the_broken_jobs(broken, problem):
    class BrokenCardLife(CardLife):
        design = broken

    with pytest.raises(AssertionError, match=problem):
        run_state_machine_as_test(BrokenCardLife, settings=settings(
            max_examples=1000, deadline=None, database=None, report_multiple_bugs=False))
