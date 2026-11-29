"""Worked answers to exercises 2, 3 and 5. Tested with pytest in test_solution.py."""
import time
from datetime import timedelta


class RecordingMailer:
    """Exercise 2: a spy for e-mail, with helpers that make assertions easy to read."""

    def __init__(self):
        self.sent = []

    def send(self, to, subject, body):
        self.sent.append((to, subject, body))

    def subjects(self):
        return [subject for _, subject, _ in self.sent]

    def sent_to(self, address):
        return [mail for mail in self.sent if mail[0] == address]

    def last(self):
        if not self.sent:
            raise LookupError("nothing has been sent")
        return self.sent[-1]


def retry(operation, *, attempts=3, sleep=time.sleep, retry_on=(Exception,)):
    """Exercise 3: call `operation()` until it works. Waits 1, 2, 4 ... seconds between tries, never after the last."""
    if attempts < 1:
        raise ValueError("attempts must be at least 1")
    for attempt in range(1, attempts + 1):
        try:
            return operation()
        except retry_on:
            if attempt == attempts:
                raise
            sleep(2 ** (attempt - 1))


class ExpiringCache:
    """Exercise 5: remembers values for `ttl` seconds, judged by a clock handed in (so tests need no waiting)."""

    def __init__(self, clock, ttl):
        self.clock = clock
        self.ttl = timedelta(seconds=ttl)
        self._items = {}

    def set(self, key, value):
        self._items[key] = (value, self.clock.now() + self.ttl)

    def get(self, key, default=None):
        if key not in self._items:
            return default
        value, expires = self._items[key]
        if self.clock.now() >= expires:
            del self._items[key]
            return default
        return value
