from statement import Purchase, Statement

COFFEE = Purchase("coffee", 200)
BOOK = Purchase("book", 500)


def total_adds_up(statement):
    return statement.total == sum(purchase.amount for purchase in statement.purchases)


def test_total_adds_up_after_every_change():
    statement = Statement()
    assert total_adds_up(statement)

    statement.add(COFFEE)
    assert total_adds_up(statement)

    statement.add(BOOK)
    assert total_adds_up(statement)

    statement.remove(BOOK)
    assert total_adds_up(statement)
