"""The coffee story, without and with the guard. Run: python demo.py"""
from pathlib import Path

from billing.closing import close_month
from billing.db import open_db
from billing.purchases import record_purchase

QUERY = Path(__file__).with_name("invariants").joinpath("INV-001.sql").read_text()


class Crash(Exception):
    pass


def crash_on_second_write():
    writes = iter([False, True])

    def hook():
        if next(writes):
            raise Crash

    return hook


def story(title, guards):
    db = open_db(guards)
    record_purchase(db, "coffee", 5, "2026-12")
    try:
        close_month(db, "2026-12", crash_on_second_write())
    except Crash:
        pass
    record_purchase(db, "book", 9, "2027-01")
    close_month(db, "2027-01")

    print(title)
    for month, items in db.execute(
        "SELECT s.month, group_concat(p.item || ' ' || p.amount, ', ') FROM statement s"
        " JOIN statement_line l ON l.statement_id = s.id"
        " JOIN purchase p ON p.id = l.purchase_id GROUP BY s.id"
    ):
        print(f"  {month} statement: {items}")
    rows = db.execute(QUERY).fetchall()
    print(f"  INV-001: {'BROKEN ' + str(rows) if rows else 'ok'}\n")


print("Coffee is bought in December. The December job puts it on the statement,")
print("then crashes before ticking it off. In January the job runs normally.\n")
story("WITHOUT THE GUARD", guards=False)
story("WITH THE GUARD", guards=True)
