"""Check the saved data against every rule in this folder. Usage: python monitoring/check.py

Run it on a schedule. It fails if any rule is broken, so it can raise an alert.
"""
import sqlite3
import sys
from pathlib import Path


def find_problems(db):
    return {
        query.stem: rows
        for query in sorted(Path(__file__).parent.glob("*.sql"))
        if (rows := db.execute(query.read_text()).fetchall())
    }


if __name__ == "__main__":
    problems = find_problems(sqlite3.connect("statements.db"))
    for rule, rows in problems.items():
        print(f"BROKEN {rule}: {rows}")
    if problems:
        sys.exit(1)
    print("All rules hold")
