"""ISBN-13. YOUR JOB: write both functions. Read tests/test_isbn.py first."""
from .errors import InvalidISBN  # noqa: F401  (you will need it)


def check_digit(first12):
    """The 13th digit for a string of 12 digits.

    Weights are 1, 3, 1, 3 ... from the left. Add up digit x weight. The check digit is the number (0 to 9) that makes the total a multiple of 10.
    """
    raise NotImplementedError("write check_digit")


def normalize_isbn(text):
    """'978-0-13-110362-7' -> '9780131103627'.

    Hyphens and spaces are allowed and removed. Raise InvalidISBN unless what is left is exactly 13 digits whose check digit is right.
    A value that is not text is also invalid.
    """
    raise NotImplementedError("write normalize_isbn")
