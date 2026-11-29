"""The three things the service needs from the outside world. Anything with these methods will do."""
from decimal import Decimal
from typing import Protocol

from .models import PaidOrder


class Gateway(Protocol):
    def charge(self, amount: Decimal, token: str, order_id: str) -> str:
        """Charge the card and return a charge id. Raises PaymentDeclined or GatewayDown."""
        ...


class Mailer(Protocol):
    def send(self, to: str, subject: str, body: str) -> None: ...


class Repo(Protocol):
    def get(self, order_id: str) -> PaidOrder | None: ...
    def save(self, paid: PaidOrder) -> None: ...
