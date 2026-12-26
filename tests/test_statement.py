import pytest

from database import load_statement, open_database, save_statement
from ledger import Purchase, read_ledger
from statement import Statement


def test_a_statement_lists_purchases_and_their_total():
    statement = Statement()
    for day in ("monday", "tuesday"):
        for purchase in read_ledger(f"examples/{day}.csv"):
            statement.add(purchase)
    assert [p.item for p in statement.purchases.values()] == ["coffee", "book"]
    assert statement.total == 700


def test_the_same_purchase_cannot_be_added_twice():
    statement = Statement()
    statement.add(Purchase(1, "coffee", 200))
    with pytest.raises(ValueError):
        statement.add(Purchase(1, "coffee", 200))


def test_a_saved_statement_can_be_loaded_again():
    db = open_database(":memory:")
    statement = Statement()
    statement.add(Purchase(1, "coffee", 200))
    save_statement(db, "asha", statement)
    assert load_statement(db, "asha") == statement
    assert load_statement(db, "ravi") == Statement()
