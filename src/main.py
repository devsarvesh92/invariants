"""Add a ledger to a customer's statement.

Usage: python src/main.py asha examples/monday.csv
"""
import sys

from database import load_statement, open_database, save_statement
from ledger import read_ledger


def add_purchases(db, customer, purchases):
    db.execute("BEGIN IMMEDIATE")  # read and save in one step: anyone else waits until we are done
    statement = load_statement(db, customer)
    for purchase in purchases:
        statement.add(purchase)
    save_statement(db, customer, statement)
    return statement


def main(customer, ledger_path):
    db = open_database("statements.db")
    statement = add_purchases(db, customer, read_ledger(ledger_path))

    print(f"Statement for {customer}")
    for purchase in statement.purchases.values():
        print(f"  {purchase.item:<10} ₹{purchase.amount}")
    print(f"  {'Total':<10} ₹{statement.total}")


if __name__ == "__main__":
    main(*sys.argv[1:])
