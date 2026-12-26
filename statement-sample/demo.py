"""The coffee story with three closing jobs. Run: python demo.py"""
from experiments.broken_designs import StatementThenTick, TickThenStatement
from experiments.crash import dies_before_saving_the_statement, dies_before_ticking
from experiments.scenario import broken_purchases, december_crashes_then_january_runs
from statement.close_month import CloseMonth

STORIES = [
    ("1. First version: save the statement, then tick", StatementThenTick, dies_before_ticking),
    ("2. Tempting fix: tick, then save the statement", TickThenStatement, dies_before_saving_the_statement),
    ("3. Final version: the statement is the truth", CloseMonth, dies_before_ticking),
]

print("Coffee is bought in December. The December job crashes between its two writes.")
print("A book is bought in January. The January job runs normally.\n")

for title, design, crash in STORIES:
    app = december_crashes_then_january_runs(design, crash)
    print(title)
    for month in ("2026-12", "2027-01"):
        lines = app.db.execute(
            "SELECT item || ' ' || amount FROM statement_line WHERE month = ? ORDER BY purchase_id", (month,)
        ).fetchall()
        print(f"   {month} statement: {', '.join(text for (text,) in lines) or '-'}")
    problems = [f"{item} is {problem}" for _, item, _, problem in broken_purchases(app)]
    print(f"   billed-once: {'BROKEN, ' + ', '.join(problems) if problems else 'ok'}\n")
