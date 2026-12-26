from typing import NamedTuple


class Purchase(NamedTuple):
    item: str
    amount: int


class Statement:
    def __init__(self):
        self.purchases = []
        self.total = 0

    def add(self, purchase):
        self.purchases.append(purchase)
        self.total += purchase.amount

    def remove(self, purchase):
        self.purchases.remove(purchase)
        self.total -= purchase.amount  # delete this line to see the test fail
