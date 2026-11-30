"""Blocking work and the state that threads share."""
import threading


class Stats:
    """Counters that many threads can add to at the same time. The lock makes each add one indivisible step."""

    def __init__(self):
        self._counts = {}
        self._lock = threading.Lock()

    def add(self, name, amount=1):
        with self._lock:
            self._counts[name] = self._counts.get(name, 0) + amount

    def get(self, name):
        with self._lock:
            return self._counts.get(name, 0)


def make_invoice(order, stats=None):
    """Pretend this is slow, blocking work (rendering a PDF, writing a file). It must not run on the event loop."""
    text = f"INV-{order.id} {order.customer} {order.sku} x{order.qty}"
    if stats is not None:
        stats.add("invoices")                           # called from a worker THREAD, hence the lock in Stats
    return text
