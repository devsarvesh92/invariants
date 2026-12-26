"""Rule: a purchase is never on two statements."""
import sqlite3

import pytest

from database import open_database, save_statement
from ledger import Entry
from statement import make_statement


def test_a_purchase_cannot_be_saved_on_a_second_statement():
    db = open_database(":memory:")
    statement = make_statement([Entry(1, "purchase", "coffee", 200)])
    save_statement(db, "asha", statement)
    with pytest.raises(sqlite3.IntegrityError):
        save_statement(db, "ravi", statement)
