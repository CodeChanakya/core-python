"""A clock you can move. Pass it to Library as `today`, and advance it in tests and demos."""
from datetime import date, timedelta


class Clock:
    def __init__(self, start):
        self.now = start

    def __call__(self):
        return self.now

    def advance(self, days):
        self.now = self.now + timedelta(days=days)
        return self.now


def at(year, month, day):
    return Clock(date(year, month, day))
