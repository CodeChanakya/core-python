"""Worked answers to exercises 2, 3 and 5. They stand alone."""


def check_digit(first12):
    """Exercise 2: the ISBN-13 check digit. Weights 1 and 3 alternate from the left."""
    if len(first12) != 12 or not first12.isdigit():
        raise ValueError("need exactly 12 digits")
    total = sum(int(digit) * (3 if index % 2 else 1) for index, digit in enumerate(first12))
    return (10 - total % 10) % 10


def fine_cents(days_late, per_day=25, cap=1000):
    """Exercise 3: the fine for a late return, 25 cents per full day, never above the cap. Not late means free."""
    return min(max(days_late, 0) * per_day, cap)


class RequestQueue:
    """Exercise 5: a first-in first-out line of people. Nobody can be in it twice. Places count from 1."""

    def __init__(self):
        self._line = []

    def add(self, person):
        if person in self._line:
            raise ValueError(f"{person} is already waiting")
        self._line.append(person)
        return len(self._line)

    def position(self, person):
        return self._line.index(person) + 1 if person in self._line else None

    def pop(self):
        """Remove and return the person at the front."""
        if not self._line:
            raise IndexError("the queue is empty")
        return self._line.pop(0)

    def remove(self, person):
        if person in self._line:
            self._line.remove(person)

    def __len__(self):
        return len(self._line)
