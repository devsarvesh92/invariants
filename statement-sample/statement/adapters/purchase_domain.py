from purchase.ports import Purchases
from statement.domain import Line


class PurchasesFromPurchaseDomain:
    """Turns purchases into statement lines, so neither domain has to know the other's words."""

    def __init__(self, purchases: Purchases):
        self.purchases = purchases

    def waiting(self, up_to):
        return [Line(p.id, p.item, p.amount) for p in self.purchases.not_billed(up_to)]

    def tick_as_billed(self, purchase_ids):
        self.purchases.tick_as_billed(purchase_ids)
