"""Eight demos of the order pipeline. Nothing here prints a time, and retries never really wait."""
import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from procsys import FakeGateway, Inventory, Order, Stats, process_orders, retry_delays


async def instant(delay):
    """A stand-in for asyncio.sleep: remembers the delay and returns at once."""
    instant.waits.append(delay)


instant.waits = []


def orders(count, sku="MS-2", qty=1, prefix="A"):
    return [Order(f"{prefix}{number:02d}", sku, qty, f"cust{number}") for number in range(1, count + 1)]


async def main():
    print("1. Eight orders, three workers, enough stock")
    stats = Stats()
    inventory, gateway = Inventory({"MS-2": 20}), FakeGateway()
    report = await process_orders(orders(8), inventory, gateway, stats=stats)
    print("   outcome:", report.by_status(), "| stock left:", inventory.available("MS-2"))
    print("   invoices written by threads:", stats.get("invoices"), "| first invoice:", report.results[0].invoice)
    print()

    print("2. Ten orders for six items")
    inventory = Inventory({"MS-2": 6})
    report = await process_orders(orders(10), inventory, FakeGateway())
    print("   outcome:", report.by_status(), "| stock left:", inventory.available("MS-2"))
    print("   one result for every order:", len(report.results) == 10)
    print()

    print("3. A busy payment gateway: retries wait 0.1 s, then 0.2 s (here, without really waiting)")
    inventory = Inventory({"MS-2": 5})
    gateway = FakeGateway(temporary_failures={"A01": 2, "A02": 9})
    instant.waits.clear()
    report = await process_orders(orders(3), inventory, gateway, workers=1, sleep=instant)
    for result in report.results:
        print(f"   {result.order_id}: {result.status:<8} after {result.attempts} attempt(s)")
    print("   delays that would have been waited:", instant.waits, "| plan for 4 attempts:", retry_delays(0.1, 4))
    print("   stock left (the failed order gave its item back):", inventory.available("MS-2"))
    print()

    print("4. A declined card is not retried, and gives the stock back")
    inventory = Inventory({"MS-2": 5})
    gateway = FakeGateway(declined={"A02"})
    report = await process_orders(orders(3), inventory, gateway)
    print("   outcome:", report.by_status(), "| A02 was charged", gateway.calls["A02"], "time | stock left:", inventory.available("MS-2"))
    print()

    print("5. The same order sent twice is processed once")
    inventory = Inventory({"MS-2": 5})
    report = await process_orders(orders(2) + orders(2), inventory, FakeGateway())
    print("   outcome:", report.by_status(), "| stock left:", inventory.available("MS-2"))
    print()

    print("6. How much runs at once")
    gateway = FakeGateway()
    report = await process_orders(orders(30), Inventory({"MS-2": 100}), gateway, workers=5, queue_size=2)
    print("   shipped:", len(report.ids("shipped")), "| never more than 5 charges at once:", gateway.max_in_flight <= 5,
          "| more than one at a time:", gateway.max_in_flight > 1)
    print()

    print("7. Why a lock: two orders race for the last item")
    for safe in (False, True):
        inventory = Inventory({"MS-2": 1}, safe=safe)
        report = await process_orders(orders(2), inventory, FakeGateway(), workers=2)
        print(f"   lock {'on ' if safe else 'off'}: shipped {len(report.ids('shipped'))}, stock left {inventory.available('MS-2')}")
    print()

    print("8. Cancelling a run gives every reservation back")
    inventory, gateway = Inventory({"MS-2": 10}), FakeGateway(hold=asyncio.Event())          # the gateway never answers
    try:
        async with asyncio.timeout(0.2):
            await process_orders(orders(6), inventory, gateway, workers=3)
    except TimeoutError:
        print("   the run was stopped by a timeout")
    print("   stock after the cancel:", inventory.available("MS-2"), "(10 at the start)")
    print("   no task left running:", len(asyncio.all_tasks()) == 1)


if __name__ == "__main__":
    asyncio.run(main())
