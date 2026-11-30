from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    id: str
    sku: str
    qty: int
    customer: str = "anonymous"


@dataclass(frozen=True)
class Result:
    """What happened to ONE order. status is: shipped, out_of_stock, declined, failed, duplicate, invalid or error."""
    order_id: str
    status: str
    attempts: int = 0
    invoice: str = ""
    detail: str = ""


@dataclass(frozen=True)
class Report:
    results: tuple                   # one Result per order, in the order the orders were given

    def by_status(self):
        counts = {}
        for result in self.results:
            counts[result.status] = counts.get(result.status, 0) + 1
        return dict(sorted(counts.items()))

    def ids(self, status):
        return [result.order_id for result in self.results if result.status == status]
