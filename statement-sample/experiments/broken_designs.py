"""Two closing jobs that look fine and are not. Compare them with statement/close_month.py."""
from dataclasses import dataclass

from statement.domain import Month, Statement
from statement.ports import Clock, PurchasesToBill, Statements


@dataclass
class StatementThenTick:
    """The first version. It trusts the tick. Breaks "never twice"."""
    purchases: PurchasesToBill
    statements: Statements
    clock: Clock

    def __call__(self, month: Month) -> None:
        waiting = self.purchases.waiting(up_to=month.last_day)
        if not self.statements.exists(month):
            self.statements.add(Statement.issue(month, self.clock(), waiting, set()))
        # crash here: on the statement, no tick, so the next month bills it again
        self.purchases.tick_as_billed({line.purchase_id for line in waiting})


@dataclass
class TickThenStatement:
    """The tempting fix: swap the two writes. Breaks "never missed"."""
    purchases: PurchasesToBill
    statements: Statements
    clock: Clock

    def __call__(self, month: Month) -> None:
        waiting = self.purchases.waiting(up_to=month.last_day)
        self.purchases.tick_as_billed({line.purchase_id for line in waiting})
        # crash here: ticked, on no statement, so nobody ever bills it
        if not self.statements.exists(month):
            self.statements.add(Statement.issue(month, self.clock(), waiting, set()))
