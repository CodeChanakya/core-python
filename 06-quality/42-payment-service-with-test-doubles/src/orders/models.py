from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal


@dataclass(frozen=True)
class Order:
    order_id: str
    email: str
    amount: Decimal
    token: str                     # a card token from the payment service, never a card number


@dataclass(frozen=True)
class PaidOrder:
    order_id: str
    email: str
    amount: Decimal
    charge_id: str
    paid_at: datetime


@dataclass(frozen=True)
class Outcome:
    status: str                    # "paid", "declined", "unavailable" or "duplicate"
    charge_id: str | None
    attempts: int
