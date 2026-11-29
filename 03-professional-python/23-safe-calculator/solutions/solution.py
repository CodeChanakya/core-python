"""Worked answers to exercises 2, 4 and 5."""
from calc import MathDomainError, ParseError, parse_number


def average(texts):
    """Exercise 2: the average of the texts that are numbers. Raises ParseError if there are none."""
    numbers = []
    for text in texts:
        try:
            numbers.append(parse_number(text))
        except ParseError:
            continue
    if not numbers:
        raise ParseError("no valid numbers")
    return sum(numbers) / len(numbers)


def percentage(part, whole):
    """Exercise 4: part as a percentage of whole. Raises MathDomainError when whole is zero."""
    if whole == 0:
        raise MathDomainError("the whole cannot be zero")
    return part * 100 / whole


class NegativeAmountError(ValueError):
    """Exercise 5: a custom error. It is a ValueError, so code that catches ValueError catches it too."""


def check_amount(amount):
    """Exercise 5: return the amount, or raise NegativeAmountError with the amount in the message."""
    if amount < 0:
        raise NegativeAmountError(f"amount cannot be negative: {amount}")
    return amount
