"""What the statement domain needs from the outside world."""
from datetime import date
from typing import Protocol

from statement.domain import Line, Month, Statement


class PurchaseAlreadyOnAStatement(Exception):
    pass


class Statements(Protocol):
    def exists(self, month: Month) -> bool: ...

    def add(self, statement: Statement) -> None:
        """Save the whole statement or nothing.

        Raises PurchaseAlreadyOnAStatement if any of its purchases is on another statement.
        """

    def already_on_a_statement(self, purchase_ids: set[int]) -> set[int]: ...


class PurchasesToBill(Protocol):
    """The purchase domain, as the statement domain sees it."""

    def waiting(self, up_to: date) -> list[Line]: ...

    def tick_as_billed(self, purchase_ids: set[int]) -> None: ...


class Clock(Protocol):
    def __call__(self) -> date: ...
