"""A tiny closing job, in the original design and the fixed design."""
import sqlite3


class Crash(Exception):
    """The job died part-way through."""


# INV-002 as a query: list every transaction that breaks the rule.
# The test uses it, and the same idea can run in production.
VIOLATIONS = """
    SELECT t.id, COUNT(l.txn_id) AS times_billed
    FROM txn t LEFT JOIN statement_line l ON l.txn_id = t.id
    GROUP BY t.id HAVING COUNT(l.txn_id) {rule}
"""
BILLED_TWICE = VIOLATIONS.format(rule="> 1")          # must never happen
NOT_BILLED_ONCE = VIOLATIONS.format(rule="<> 1")      # must be empty once the job has finished


def new_db(fixed):
    db = sqlite3.connect(":memory:", isolation_level=None)  # every write is saved at once
    unique = "UNIQUE" if fixed else ""
    db.execute("CREATE TABLE txn (id INTEGER PRIMARY KEY, billed INTEGER DEFAULT 0)")
    db.execute("CREATE TABLE statement (id INTEGER PRIMARY KEY)")
    db.execute(f"CREATE TABLE statement_line (statement_id INTEGER, txn_id INTEGER {unique})")
    return db


def run_closing_job(db, fixed, crash_after=None):
    """Bill every unbilled transaction. crash_after=N kills the job after N writes."""
    writes = 0

    def write(sql, *args):
        nonlocal writes
        if writes == crash_after:
            raise Crash
        db.execute(sql, args)
        writes += 1

    todo = [row[0] for row in db.execute("SELECT id FROM txn WHERE billed = 0")]
    if not todo:
        return
    write("INSERT INTO statement DEFAULT VALUES")
    statement = db.execute("SELECT MAX(id) FROM statement").fetchone()[0]
    # In the fixed design, a transaction that is already claimed is skipped.
    insert = "INSERT OR IGNORE" if fixed else "INSERT"
    for txn in todo:
        write(f"{insert} INTO statement_line VALUES (?, ?)", statement, txn)
        write("UPDATE txn SET billed = 1 WHERE id = ?", txn)
