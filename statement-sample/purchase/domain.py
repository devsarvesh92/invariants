"""The purchase domain: what the customer bought. It knows nothing about statements."""
from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Purchase:
    id: int
    item: str
    amount: int
    posted_on: date  # the day we recorded it, which decides the month it is billed for

    def __post_init__(self):
        if self.amount <= 0:  # purchase/amount-above-zero
            raise ValueError("a purchase must cost more than zero")
