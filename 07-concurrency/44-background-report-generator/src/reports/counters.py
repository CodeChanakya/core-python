"""Two counters. One loses updates when threads overlap; one uses a lock."""
import threading


class UnsafeCounter:
    """`self.value += 1` looks like one step, but it is three: read, add, write. Another thread can
    slip in between. `between` is a hook that runs between the read and the write, so a test can
    force the overlap instead of hoping for it."""

    def __init__(self, between=lambda: None):
        self.value = 0
        self._between = between

    def increment(self):
        current = self.value             # 1. read
        self._between()                  # (another thread may run here)
        self.value = current + 1         # 3. write back a number that may already be out of date


class SafeCounter:
    def __init__(self):
        self._value = 0
        self._lock = threading.Lock()

    def increment(self):
        with self._lock:                 # only one thread at a time may be inside this block
            self._value += 1

    @property
    def value(self):
        with self._lock:
            return self._value
