"""Make a statement from a ledger. Usage: python src/main.py examples/asha.csv"""
import sys
from pathlib import Path

from database import open_database, save_statement
from ledger import read_ledger
from statement import make_statement


def main(ledger_path):
    customer = Path(ledger_path).stem
    statement = make_statement(read_ledger(ledger_path))
    save_statement(open_database("statements.db"), customer, statement)

    print(f"Statement for {customer}")
    for purchase in statement.purchases.values():
        print(f"  {purchase.item:<10} ₹{purchase.amount}")
    print(f"  {'Total':<10} ₹{statement.total}")


if __name__ == "__main__":
    main(sys.argv[1])
