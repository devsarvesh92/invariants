"""Rule: a purchase is never on two statements."""
import sqlite3

import pytest

from database import open_database, save_statement
from ledger import Purchase
from statement import Statement


def test_a_purchase_cannot_be_saved_on_a_second_statement():
    db = open_database(":memory:")
    statement = Statement()
    statement.add(Purchase(1, "coffee", 200))
    save_statement(db, "asha", statement)
    with pytest.raises(sqlite3.IntegrityError):
        save_statement(db, "ravi", statement)
