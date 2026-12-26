import csv
from dataclasses import dataclass


@dataclass(frozen=True)
class Purchase:
    id: int
    item: str
    amount: int


def read_ledger(path):
    with open(path, newline="") as file:
        return [
            Purchase(int(row["id"]), row["item"], int(row["amount"]))
            for row in csv.DictReader(file)
        ]
