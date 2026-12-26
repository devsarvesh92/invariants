"""The coffee story, told once and used by both the demo and the tests."""
from datetime import date
from pathlib import Path

from app import App
from experiments.crash import Crash
from statement.close_month import CloseMonth
from statement.domain import Month

DECEMBER, JANUARY = Month(2026, 12), Month(2027, 1)
CHECK = (
    Path(__file__).parent.parent / "statement/invariants/billed-once/check.sql"
).read_text()


class Calendar:
    def __init__(self, today):
        self.today = today

    def __call__(self):
        return self.today


def new_app(design, today):
    """The app with one of the three closing jobs. The broken ones run without the database guard."""
    app = App(Calendar(today))
    app.close_month = design(app.purchases_to_bill, app.statements, app.clock)
    if design is not CloseMonth:
        app.db.execute("DROP INDEX one_statement_per_purchase")
    return app


def broken_purchases(app):
    """Run the production check. An empty list means the rule holds."""
    return app.db.execute(CHECK).fetchall()


def december_crashes_then_january_runs(design, crash):
    app = new_app(design, today=date(2026, 12, 5))
    app.record_purchase("coffee", 5)

    app.clock.today = date(2027, 1, 1)
    try:
        crash(app.close_month)(DECEMBER)
    except Crash:
        pass

    app.record_purchase("book", 9)
    app.clock.today = date(2027, 2, 1)
    app.close_month(JANUARY)
    return app
