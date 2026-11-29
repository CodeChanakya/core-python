"""The business rules. Everything the service touches is handed to it, so a test can hand it stand-ins."""
import time

from .errors import GatewayDown, PaymentDeclined
from .models import Outcome, PaidOrder


class OrderService:
    def __init__(self, gateway, mailer, repo, clock, sleep=time.sleep, max_attempts=3):
        self.gateway = gateway
        self.mailer = mailer
        self.repo = repo
        self.clock = clock
        self.sleep = sleep
        self.max_attempts = max_attempts

    def place_order(self, order):
        earlier = self.repo.get(order.order_id)
        if earlier is not None:                                  # the same order twice must never charge twice
            return Outcome("duplicate", earlier.charge_id, 0)

        attempts = 0
        while True:
            attempts += 1
            try:
                charge_id = self.gateway.charge(order.amount, order.token, order.order_id)
                break
            except PaymentDeclined as error:
                self.mailer.send(order.email, "Payment declined", f"Your card was declined: {error}")
                return Outcome("declined", None, attempts)
            except GatewayDown:
                if attempts >= self.max_attempts:
                    self.mailer.send(order.email, "We could not take payment",
                                     "Our payment service is unavailable. You have not been charged. "
                                     "Please try again later.")
                    return Outcome("unavailable", None, attempts)
                self.sleep(2 ** (attempts - 1))                  # wait 1 second, then 2, then 4 ...

        self.repo.save(PaidOrder(order.order_id, order.email, order.amount, charge_id, self.clock.now()))
        self.mailer.send(order.email, f"Order {order.order_id} confirmed",
                         f"We charged ${order.amount} (charge {charge_id}). Thank you!")
        return Outcome("paid", charge_id, attempts)
