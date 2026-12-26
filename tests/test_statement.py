import pytest

from ledger import Entry, read_ledger
from statement import make_statement


def test_a_statement_lists_purchases_and_their_total():
    statement = make_statement([Entry(1, "purchase", "coffee", 200), Entry(2, "purchase", "book", 500)])
    assert [p.item for p in statement.purchases.values()] == ["coffee", "book"]
    assert statement.total == 700


def test_a_cancelled_purchase_is_not_on_the_statement():
    statement = make_statement(read_ledger("examples/asha.csv"))
    assert [p.item for p in statement.purchases.values()] == ["coffee"]


@pytest.mark.parametrize("bad_entry", [
    Entry(1, "purchase", "coffee", 200),  # the same purchase again
    Entry(9, "cancel", "book", 500),  # never bought
    Entry(2, "gift", "book", 500),  # not a type we know
])
def test_a_ledger_that_makes_no_sense_is_refused(bad_entry):
    with pytest.raises(ValueError):
        make_statement([Entry(1, "purchase", "coffee", 200), bad_entry])
