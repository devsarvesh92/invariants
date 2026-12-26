"""Rule: the total on a statement always equals the sum of its purchases."""
from concurrent.futures import ThreadPoolExecutor

from check import find_problems
from database import load_statement, open_database, save_statement
from ledger import Purchase
from main import add_purchases
from statement import Statement

COFFEE = Purchase(1, "coffee", 200)
BOOK = Purchase(2, "book", 500)


def total_adds_up(statement):
    return statement.total == sum(p.amount for p in statement.purchases.values())


def test_total_adds_up_after_every_purchase():
    statement = Statement()
    assert total_adds_up(statement)

    statement.add(COFFEE)
    assert total_adds_up(statement)

    statement.add(BOOK)
    assert total_adds_up(statement)


def test_total_adds_up_when_purchases_arrive_at_the_same_moment(tmp_path):
    path = tmp_path / "statements.db"
    open_database(path)

    def buy(id):
        add_purchases(open_database(path), "asha", [Purchase(id, "coffee", 200)])

    with ThreadPoolExecutor(max_workers=10) as people:
        list(people.map(buy, range(20)))

    statement = load_statement(open_database(path), "asha")
    assert len(statement.purchases) == 20  # none was lost
    assert total_adds_up(statement)


def test_monitoring_notices_a_wrong_total():
    db = open_database(":memory:")
    save_statement(db, "asha", Statement({1: COFFEE, 2: BOOK}, total=700))
    assert find_problems(db) == {}

    save_statement(db, "asha", Statement({1: COFFEE, 2: BOOK}, total=200))
    assert find_problems(db) == {"total_adds_up": [("asha", 200, 700)]}
