from dataclasses import dataclass, field

from ledger import Entry


@dataclass
class Statement:
    purchases: dict[int, Entry] = field(default_factory=dict)
    total: int = 0

    def add(self, entry):
        if entry.id in self.purchases:
            raise ValueError(f"purchase {entry.id} is already on this statement")
        self.purchases[entry.id] = entry
        self.total += entry.amount

    def cancel(self, entry):
        if entry.id not in self.purchases:
            raise ValueError(f"purchase {entry.id} is not on this statement")
        purchase = self.purchases.pop(entry.id)
        self.total -= purchase.amount  # delete this line to see the checks fail


def make_statement(entries):
    statement = Statement()
    for entry in entries:
        if entry.type == "purchase":
            statement.add(entry)
        elif entry.type == "cancel":
            statement.cancel(entry)
        else:
            raise ValueError(f"unknown entry type: {entry.type}")
    return statement
