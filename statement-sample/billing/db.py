import sqlite3
from pathlib import Path

HERE = Path(__file__).parent


def open_db(guards=True):
    """guards=False gives the database as it was before the exercise."""
    db = sqlite3.connect(":memory:", isolation_level=None)  # each write is saved at once
    db.execute("PRAGMA foreign_keys = ON")
    db.executescript((HERE / "schema.sql").read_text())
    if guards:
        db.executescript((HERE / "guards.sql").read_text())
    return db
