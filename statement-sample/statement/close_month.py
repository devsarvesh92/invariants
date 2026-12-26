from dataclasses import dataclass

from statement.domain import Month, Statement
from statement.ports import Clock, PurchasesToBill, Statements


@dataclass
class CloseMonth:
    """Make the statement for one month.

    It saves to two domains, one after the other, so it can crash in between.
    That is safe: the statement is the truth, the tick only copies it, and
    the next run finishes whatever was left.
    """
    purchases: PurchasesToBill
    statements: Statements
    clock: Clock

    def __call__(self, month: Month) -> None:
        waiting = self.purchases.waiting(up_to=month.last_day)
        ids = {line.purchase_id for line in waiting}

        if not self.statements.exists(month):
            already = self.statements.already_on_a_statement(ids)
            self.statements.add(Statement.issue(month, self.clock(), waiting, already))
        # a crash here leaves purchases that are on a statement but not ticked
        self.purchases.tick_as_billed(self.statements.already_on_a_statement(ids))
