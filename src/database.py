import sqlite3

from ledger import Purchase
from statement import Statement

TABLES = """
CREATE TABLE IF NOT EXISTS statement (
    customer TEXT PRIMARY KEY,
    total    INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS statement_purchase (
    purchase_id INTEGER PRIMARY KEY,  -- purchase_never_on_two_statements: a purchase can be saved only once
    customer    TEXT NOT NULL REFERENCES statement(customer),
    item        TEXT NOT NULL,
    amount      INTEGER NOT NULL
);
"""


def open_database(path):
    db = sqlite3.connect(path)
    db.executescript(TABLES)
    return db


def load_statement(db, customer):
    """The customer's saved statement, or an empty one."""
    row = db.execute("SELECT total FROM statement WHERE customer = ?", (customer,)).fetchone()
    purchases = db.execute(
        "SELECT purchase_id, item, amount FROM statement_purchase WHERE customer = ? ORDER BY purchase_id",
        (customer,),
    )
    return Statement({id: Purchase(id, item, amount) for id, item, amount in purchases}, row[0] if row else 0)


def save_statement(db, customer, statement):
    """Save the statement, replacing the customer's earlier one."""
    with db:  # save everything or nothing
        db.execute("DELETE FROM statement_purchase WHERE customer = ?", (customer,))
        db.execute("REPLACE INTO statement VALUES (?, ?)", (customer, statement.total))
        db.executemany(
            "INSERT INTO statement_purchase VALUES (?, ?, ?, ?)",
            [(p.id, customer, p.item, p.amount) for p in statement.purchases.values()],
        )
