"""Worked answers to exercises 2, 4 and 5."""


def discount(price, percent=10, *, minimum=0):
    """Exercise 2: price after a percentage discount, never below `minimum`."""
    return round(max(price * (100 - percent) / 100, minimum), 2)


def average_of(*numbers):
    """Exercise 4: the mean of any number of values, and a clear error for none."""
    if not numbers:
        raise ValueError("average_of needs at least one number")
    return sum(numbers) / len(numbers)


def power(base, exponent):
    """Exercise 5: base ** exponent for whole exponents, written as a function that calls itself."""
    if exponent < 0:
        return 1 / power(base, -exponent)
    if exponent == 0:
        return 1
    return base * power(base, exponent - 1)
