"""What the purchase domain needs from the outside world."""
from datetime import date
from typing import Protocol

from purchase.domain import Purchase


class Purchases(Protocol):
    def next_id(self) -> int: ...

    def add(self, purchase: Purchase) -> None: ...

    def not_billed(self, up_to: date) -> list[Purchase]:
        """Purchases posted on or before this day that have no "billed" tick yet."""

    def tick_as_billed(self, purchase_ids: set[int]) -> None: ...


class Clock(Protocol):
    def __call__(self) -> date: ...
