from datetime import UTC, datetime


class FixedClock:
    def __init__(self, moment):
        self.moment = moment

    def now(self):
        return self.moment


def stamp(clock=None):
    moment = clock.now() if clock else datetime.now(UTC)
    return moment.strftime("%Y-%m-%d %H:%M")


try:
    assert stamp() == "2026-06-15 12:00"
except AssertionError:
    print("with the real clock: AssertionError, a test cannot know the time in advance")

fixed = FixedClock(datetime(2026, 6, 15, 12, 0, tzinfo=UTC))
assert stamp(fixed) == "2026-06-15 12:00"
print("with a fixed clock : passes today, tomorrow and in ten years")
