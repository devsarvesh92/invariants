def close_month(db, month, after_write=lambda: None):
    """Put every purchase that is not billed yet on this month's statement.

    after_write runs after every write, so a test can stop the job there.
    """
    db.execute("INSERT INTO statement (month) VALUES (?) ON CONFLICT DO NOTHING", (month,))
    after_write()
    statement_id = db.execute("SELECT id FROM statement WHERE month = ?", (month,)).fetchone()[0]

    todo = db.execute(
        "SELECT id FROM purchase WHERE billed = 0 AND month <= ? ORDER BY id", (month,)
    ).fetchall()
    for (purchase_id,) in todo:
        db.execute(
            "INSERT INTO statement_line (statement_id, purchase_id) VALUES (?, ?)"
            " ON CONFLICT DO NOTHING",
            (statement_id, purchase_id),
        )
        after_write()
        db.execute("UPDATE purchase SET billed = 1 WHERE id = ?", (purchase_id,))
        after_write()
