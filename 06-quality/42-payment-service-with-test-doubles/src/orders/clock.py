from datetime import UTC, datetime


class SystemClock:
    """The real clock. Tests use a FixedClock instead."""

    def now(self):
        return datetime.now(UTC)
