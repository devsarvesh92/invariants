"""The statement domain: what the customer is asked to pay for one month."""
import calendar
from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True, order=True)
class Month:
    year: int
    number: int

    @property
    def last_day(self) -> date:
        return date(self.year, self.number, calendar.monthrange(self.year, self.number)[1])

    def __str__(self):
        return f"{self.year}-{self.number:02}"


@dataclass(frozen=True)
class Line:
    """One purchase, as printed on a statement."""
    purchase_id: int
    item: str
    amount: int


class MonthNotOver(Exception):
    pass


@dataclass(frozen=True)
class Statement:
    month: Month
    lines: tuple[Line, ...]

    @classmethod
    def issue(cls, month: Month, today: date, waiting: list[Line], already_on_a_statement: set[int]):
        if today <= month.last_day:  # statement/only-finished-months
            raise MonthNotOver(f"{month} is not over yet")

        # statement/billed-once: everything waiting goes on, unless it is on one already
        return cls(month, tuple(
            line for line in waiting if line.purchase_id not in already_on_a_statement
        ))
