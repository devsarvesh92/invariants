import sqlite3

from statement.ports import PurchaseAlreadyOnAStatement

SCHEMA = """
CREATE TABLE IF NOT EXISTS statement (
    month TEXT PRIMARY KEY                          -- statement/one-per-month, '2026-12'
);
CREATE TABLE IF NOT EXISTS statement_line (
    month       TEXT NOT NULL REFERENCES statement(month),
    purchase_id INTEGER NOT NULL,
    item        TEXT NOT NULL,
    amount      INTEGER NOT NULL
);
-- statement/billed-once: the last line of defence, even if the code is wrong
CREATE UNIQUE INDEX IF NOT EXISTS one_statement_per_purchase ON statement_line (purchase_id);
"""


class SqliteStatements:
    def __init__(self, db):
        self.db = db
        db.executescript(SCHEMA)

    def exists(self, month):
        row = self.db.execute("SELECT 1 FROM statement WHERE month = ?", (str(month),)).fetchone()
        return row is not None

    def add(self, statement):
        month = str(statement.month)
        try:
            with self.db:  # all of it is saved, or none of it
                self.db.execute("INSERT INTO statement (month) VALUES (?)", (month,))
                self.db.executemany(
                    "INSERT INTO statement_line (month, purchase_id, item, amount) VALUES (?, ?, ?, ?)",
                    [(month, line.purchase_id, line.item, line.amount) for line in statement.lines],
                )
        except sqlite3.IntegrityError as error:
            if "statement_line.purchase_id" in str(error):
                raise PurchaseAlreadyOnAStatement(month) from error
            raise

    def already_on_a_statement(self, purchase_ids):
        rows = self.db.execute("SELECT purchase_id FROM statement_line")
        return {purchase_id for (purchase_id,) in rows} & purchase_ids
