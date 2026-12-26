"""The smaller rules, each kept by one object or one table."""
import sqlite3
from datetime import date

import pytest

from app import App
from purchase.domain import Purchase
from statement.domain import Month, MonthNotOver, Statement

DECEMBER = Month(2026, 12)


def test_purchase_amount_above_zero():
    with pytest.raises(ValueError):
        Purchase(1, "coffee", 0, date(2026, 12, 5))


def test_purchase_never_backdated():
    app = App(clock=lambda: date(2027, 1, 2))
    assert app.record_purchase("coffee", 5).posted_on == date(2027, 1, 2)


def test_statement_only_for_finished_months():
    app = App(clock=lambda: date(2026, 12, 31))
    with pytest.raises(MonthNotOver):
        app.close_month(DECEMBER)


def test_statement_one_per_month():
    app = App(clock=lambda: date(2027, 1, 1))
    app.statements.add(Statement(DECEMBER, ()))
    with pytest.raises(sqlite3.IntegrityError):
        app.statements.add(Statement(DECEMBER, ()))
