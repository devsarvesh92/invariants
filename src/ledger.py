import csv
from dataclasses import dataclass


@dataclass(frozen=True)
class Entry:
    id: int  # the purchase it is about, so a cancel has the same id as its purchase
    type: str  # "purchase" or "cancel"
    item: str
    amount: int


def read_ledger(path):
    with open(path, newline="") as file:
        return [
            Entry(int(row["id"]), row["type"], row["item"], int(row["amount"]))
            for row in csv.DictReader(file)
        ]
