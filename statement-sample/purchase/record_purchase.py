from dataclasses import dataclass

from purchase.domain import Purchase
from purchase.ports import Clock, Purchases


@dataclass
class RecordPurchase:
    purchases: Purchases
    clock: Clock

    def __call__(self, item: str, amount: int) -> Purchase:
        # purchase/never-backdated: the date comes from the clock, not from the caller
        purchase = Purchase(self.purchases.next_id(), item, amount, posted_on=self.clock())
        self.purchases.add(purchase)
        return purchase
