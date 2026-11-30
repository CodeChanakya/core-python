"""Worked answers to exercises 2, 3 and 5. They stand alone."""


def percent_of(cents, percent):
    """Exercise 2: percent% of cents, rounded half up, with integers only."""
    if cents < 0 or not 0 <= percent <= 100:
        raise ValueError("cents must not be negative and percent must be between 0 and 100")
    return (cents * percent + 50) // 100


def three_for_two(unit_prices):
    """Exercise 3: take the prices of every item bought. In each group of three, dearest first, the cheapest is free.
    Returns the cents taken off."""
    ordered = sorted(unit_prices, reverse=True)
    return sum(ordered[index] for index in range(2, len(ordered), 3))


def reachable(table, start):
    """Exercise 5: every state you can get to from `start` by following the table, not counting `start` unless it loops back."""
    seen, pending = set(), list(table.get(start, ()))
    while pending:
        state = pending.pop()
        if state not in seen:
            seen.add(state)
            pending.extend(table.get(state, ()))
    return seen
