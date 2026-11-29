"""Five orders, each handled by the real service with stand-ins in place of the outside world."""
from datetime import UTC, datetime
from decimal import Decimal

from orders.doubles import FakeRepo, FixedClock, SleepRecorder, SpyMailer, StubGateway
from orders.errors import GatewayDown, PaymentDeclined
from orders.models import Order
from orders.service import OrderService

NOON = datetime(2026, 6, 15, 12, 0, tzinfo=UTC)
ORDER = Order("o-1", "ana@shop.test", Decimal("19.99"), "tok_visa")


def run(title, *outcomes, order=ORDER, repo=None, max_attempts=3):
    gateway, mailer, sleeper = StubGateway(*outcomes), SpyMailer(), SleepRecorder()
    repo = repo or FakeRepo()
    service = OrderService(gateway, mailer, repo, FixedClock(NOON), sleep=sleeper, max_attempts=max_attempts)
    outcome = service.place_order(order)
    print(title)
    print(f"   result        : {outcome.status} (attempts: {outcome.attempts}, charge: {outcome.charge_id})")
    print(f"   gateway calls : {len(gateway.calls)} | waits: {sleeper.calls} | saved orders: {len(repo)}")
    print(f"   e-mails       : {mailer.subjects()}")
    print()
    return service, repo


def main():
    run("1. The card works", "ch_100")
    run("2. The card is declined (no retry)", PaymentDeclined("insufficient funds"))
    run("3. The service is down twice, then works", GatewayDown("timeout"), GatewayDown("timeout"), "ch_101")
    run("4. The service stays down", GatewayDown("a"), GatewayDown("b"), GatewayDown("c"))
    service, repo = run("5. Order o-1 placed once...", "ch_102")
    print("   ...and placed again:")
    again = service.place_order(ORDER)
    print(f"   result        : {again.status}, the gateway was not called again: {len(service.gateway.calls) == 1}")
    print("   paid at       :", repo.get("o-1").paid_at.isoformat())


if __name__ == "__main__":
    main()
