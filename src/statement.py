from dataclasses import dataclass, field

from ledger import Purchase


@dataclass
class Statement:
    purchases: dict[int, Purchase] = field(default_factory=dict)
    total: int = 0

    def add(self, purchase):
        if purchase.id in self.purchases:
            raise ValueError(f"purchase {purchase.id} is already on this statement")
        self.purchases[purchase.id] = purchase
        self.total += purchase.amount  # delete this line to see the bug
