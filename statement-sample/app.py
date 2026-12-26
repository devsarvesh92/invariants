"""Plugs the adapters into the ports. The only place that knows about all of them."""
import sqlite3

from purchase.adapters.sqlite import SqlitePurchases
from purchase.record_purchase import RecordPurchase
from statement.adapters.purchase_domain import PurchasesFromPurchaseDomain
from statement.adapters.sqlite import SqliteStatements
from statement.close_month import CloseMonth


class App:
    def __init__(self, clock, database=":memory:"):
        self.db = sqlite3.connect(database)
        self.clock = clock
        purchases = SqlitePurchases(self.db)
        self.purchases_to_bill = PurchasesFromPurchaseDomain(purchases)
        self.statements = SqliteStatements(self.db)
        self.record_purchase = RecordPurchase(purchases, clock)
        self.close_month = CloseMonth(self.purchases_to_bill, self.statements, clock)
