from datetime import date

from purchase.domain import Purchase

SCHEMA = """
CREATE TABLE IF NOT EXISTS purchase (
    id        INTEGER PRIMARY KEY,
    item      TEXT NOT NULL,
    amount    INTEGER NOT NULL CHECK (amount > 0),  -- purchase/amount-above-zero
    posted_on TEXT NOT NULL,                        -- '2026-12-05'
    billed    INTEGER NOT NULL DEFAULT 0            -- the tick
);
"""


class SqlitePurchases:
    def __init__(self, db):
        self.db = db
        db.executescript(SCHEMA)

    def next_id(self):
        return self.db.execute("SELECT COALESCE(MAX(id), 0) + 1 FROM purchase").fetchone()[0]

    def add(self, purchase):
        with self.db:
            self.db.execute(
                "INSERT INTO purchase (id, item, amount, posted_on) VALUES (?, ?, ?, ?)",
                (purchase.id, purchase.item, purchase.amount, purchase.posted_on.isoformat()),
            )

    def not_billed(self, up_to):
        rows = self.db.execute(
            "SELECT id, item, amount, posted_on FROM purchase"
            " WHERE billed = 0 AND posted_on <= ? ORDER BY id",
            (up_to.isoformat(),),
        )
        return [Purchase(i, item, amount, date.fromisoformat(day)) for i, item, amount, day in rows]

    def tick_as_billed(self, purchase_ids):
        with self.db:
            self.db.executemany(
                "UPDATE purchase SET billed = 1 WHERE id = ?", [(i,) for i in purchase_ids]
            )
