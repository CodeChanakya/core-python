"""A pretend payment service. It fails exactly as often as you say, so tests never depend on luck."""
import asyncio
from collections import defaultdict

from .errors import PaymentDeclined, TemporaryError


class FakeGateway:
    def __init__(self, temporary_failures=None, declined=(), hold=None):
        self.temporary_failures = dict(temporary_failures or {})      # order id -> how many times it fails before working
        self.declined = set(declined)
        self.hold = hold                                              # an asyncio.Event: charges wait for it (to test cancellation)
        self.calls = defaultdict(int)
        self.charged = []
        self.in_flight = 0
        self.max_in_flight = 0

    async def charge(self, order):
        self.calls[order.id] += 1
        self.in_flight += 1
        self.max_in_flight = max(self.max_in_flight, self.in_flight)
        try:
            for _ in range(3):
                await asyncio.sleep(0)                                # the network call: other tasks run while we wait
            if self.hold is not None:
                await self.hold.wait()
            if order.id in self.declined:
                raise PaymentDeclined(f"card refused for {order.id}")
            if self.calls[order.id] <= self.temporary_failures.get(order.id, 0):
                raise TemporaryError(f"gateway busy for {order.id}")
            self.charged.append(order.id)
        finally:
            self.in_flight -= 1
