"""Stand-ins for tests and demos. Each one is tiny, and each one is tested in tests/test_doubles.py."""


class FixedClock:
    """A clock that says the same time until you move it."""

    def __init__(self, start):
        self._now = start

    def now(self):
        return self._now

    def advance(self, seconds):
        from datetime import timedelta
        self._now += timedelta(seconds=seconds)


class StubGateway:
    """A STUB: gives canned answers, in order. An exception in the list is raised; anything else is returned.
    It also notes every call, so it doubles as a spy."""

    def __init__(self, *outcomes):
        self._outcomes = list(outcomes)
        self.calls = []

    def charge(self, amount, token, order_id):
        self.calls.append((amount, token, order_id))
        if not self._outcomes:
            raise AssertionError("StubGateway was asked more times than it has answers for")
        outcome = self._outcomes.pop(0)
        if isinstance(outcome, Exception):
            raise outcome
        return outcome


class SpyMailer:
    """A SPY: it does nothing except remember what it was asked to send."""

    def __init__(self):
        self.sent = []

    def send(self, to, subject, body):
        self.sent.append((to, subject, body))

    def subjects(self):
        return [subject for _, subject, _ in self.sent]


class FakeRepo:
    """A FAKE: a real, working repository, just kept in a dictionary instead of a database."""

    def __init__(self):
        self._rows = {}

    def get(self, order_id):
        return self._rows.get(order_id)

    def save(self, paid):
        self._rows[paid.order_id] = paid

    def __len__(self):
        return len(self._rows)


class SleepRecorder:
    """Replaces time.sleep: nobody waits, and the test can see how long the code WOULD have waited."""

    def __init__(self):
        self.calls = []

    def __call__(self, seconds):
        self.calls.append(seconds)
