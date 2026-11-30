"""The pipeline: a producer, a bounded queue, several workers, and one Result for every order."""
import asyncio

from .errors import PaymentDeclined, TemporaryError
from .invoices import make_invoice
from .models import Report, Result
from .retry import retry


async def process_orders(orders, inventory, gateway, *, workers=3, queue_size=4, sleep=asyncio.sleep, attempts=3, stats=None):
    """Process every order and return a Report with one Result per order, in the order given.

    Failures are RESULTS, never exceptions, so one bad order cannot stop the others.
    If the whole run is cancelled, every reservation that was not completed is given back.
    """
    if workers < 1 or queue_size < 1:
        raise ValueError("workers and queue_size must be at least 1")
    orders = list(orders)
    queue = asyncio.Queue(maxsize=queue_size)            # a full queue makes the producer wait: back-pressure
    results = [None] * len(orders)
    seen = set()

    async def handle(order):
        if order.id in seen:                             # no await between the check and the add: safe on one event loop
            return Result(order.id, "duplicate", detail="this order id was already processed")
        seen.add(order.id)
        if not isinstance(order.qty, int) or isinstance(order.qty, bool) or order.qty < 1:
            return Result(order.id, "invalid", detail="quantity must be a whole number of at least 1")
        reserved, finished = False, False
        try:
            if not await inventory.reserve(order.sku, order.qty):
                finished = True
                return Result(order.id, "out_of_stock")
            reserved = True
            try:
                (_, used) = await retry(lambda: gateway.charge(order), attempts=attempts, sleep=sleep)
            except PaymentDeclined as error:
                return Result(order.id, "declined", attempts=1, detail=str(error))
            except TemporaryError as error:
                return Result(order.id, "failed", attempts=error.attempts, detail=str(error))
            invoice = await asyncio.to_thread(make_invoice, order, stats)
            finished = True
            return Result(order.id, "shipped", attempts=used, invoice=invoice)
        except Exception as error:                       # noqa: BLE001  a bug in one order must not stop the others
            return Result(order.id, "error", detail=f"{type(error).__name__}: {error}")
        finally:
            if reserved and not finished:                # declined, failed, errored or CANCELLED: give the stock back
                inventory.release(order.sku, order.qty)

    async def worker():
        while True:
            item = await queue.get()
            try:
                if item is None:
                    return
                index, order = item
                results[index] = await handle(order)
            finally:
                queue.task_done()

    async def producer():
        for item in enumerate(orders):
            await queue.put(item)
        for _ in range(workers):
            await queue.put(None)                        # one "stop" marker for each worker

    async with asyncio.TaskGroup() as group:
        group.create_task(producer())
        for _ in range(workers):
            group.create_task(worker())
    return Report(tuple(results))
