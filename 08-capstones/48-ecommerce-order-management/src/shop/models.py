"""The things the shop talks about. Prices are whole cents."""
from dataclasses import dataclass, field
from enum import Enum

TIERS = ("standard", "silver", "gold")


class Status(Enum):
    NEW = "new"
    PAID = "paid"
    SHIPPED = "shipped"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"


# The whole life cycle in one table: from each status, the statuses an order may move to.
ALLOWED = {
    Status.NEW: frozenset({Status.PAID, Status.CANCELLED}),
    Status.PAID: frozenset({Status.SHIPPED, Status.CANCELLED}),
    Status.SHIPPED: frozenset({Status.DELIVERED}),
    Status.DELIVERED: frozenset(),
    Status.CANCELLED: frozenset(),
}


@dataclass(frozen=True)
class Product:
    sku: str
    name: str
    price_cents: int

    def __post_init__(self):
        if not self.sku.strip() or not self.name.strip():
            raise ValueError("a product needs a sku and a name")
        if isinstance(self.price_cents, bool) or not isinstance(self.price_cents, int) or self.price_cents <= 0:
            raise ValueError("price_cents must be a whole number above zero")


@dataclass(frozen=True)
class Customer:
    name: str
    tier: str = "standard"

    def __post_init__(self):
        if not self.name.strip():
            raise ValueError("a customer needs a name")
        if self.tier not in TIERS:
            raise ValueError(f"tier must be one of {', '.join(TIERS)}")


@dataclass(frozen=True)
class Line:
    """One row of an order. It COPIES the name and price when the order is placed, so later price changes cannot touch it."""
    sku: str
    name: str
    unit_cents: int
    qty: int

    @property
    def total_cents(self):
        return self.unit_cents * self.qty


@dataclass(frozen=True)
class Quote:
    """What an order costs, and why."""
    subtotal_cents: int
    discounts: tuple          # of (name, cents) pairs
    shipping_cents: int
    total_cents: int


@dataclass(frozen=True)
class Event:
    """Told to every listener when an order changes status. `old` is None for a new order."""
    order_id: str
    old: Status | None
    new: Status


@dataclass
class Order:
    id: str
    customer: Customer
    lines: tuple
    quote: Quote
    status: Status = Status.NEW
    history: list = field(default_factory=list)       # the statuses it has been in, in order

    def __post_init__(self):
        self.history.append(self.status)
