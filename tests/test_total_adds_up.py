"""Rule: the total on a statement always equals the sum of its purchases."""
from check import find_problems
from database import open_database, save_statement
from ledger import Entry
from statement import make_statement

LEDGER = [
    Entry(1, "purchase", "coffee", 200),
    Entry(2, "purchase", "book", 500),
    Entry(2, "remove", "book", 500),
    Entry(3, "purchase", "coffee", 200),
    Entry(1, "remove", "coffee", 200),
]


def test_total_adds_up_after_every_entry():
    for count in range(len(LEDGER) + 1):
        statement = make_statement(LEDGER[:count])
        assert statement.total == sum(p.amount for p in statement.purchases.values())


def test_monitoring_notices_a_wrong_total():
    db = open_database(":memory:")
    save_statement(db, "asha", make_statement(LEDGER[:1]))
    assert find_problems(db) == {}

    db.execute("UPDATE statement SET total = 700")  # someone edits the data by hand
    assert find_problems(db) == {"total_adds_up": [("asha", 700, 200)]}
