"""ISBN-13: twelve digits and a check digit."""
from .errors import InvalidISBN


def check_digit(first12):
    """The 13th digit for a string of 12 digits. Weights 1, 3, 1, 3 ... then the number that makes the total a multiple of 10."""
    total = sum(int(digit) * (3 if position % 2 else 1) for position, digit in enumerate(first12))
    return (10 - total % 10) % 10


def normalize_isbn(text):
    """'978-0-13-110362-7' -> '9780131103627'. Raises InvalidISBN unless it is 13 digits with a correct check digit."""
    if not isinstance(text, str):
        raise InvalidISBN("an ISBN is text")
    digits = text.replace("-", "").replace(" ", "")
    if len(digits) != 13 or not digits.isascii() or not digits.isdigit():
        raise InvalidISBN(f"{text!r} is not 13 digits")
    if check_digit(digits[:12]) != int(digits[12]):
        raise InvalidISBN(f"{text!r} has a wrong check digit")
    return digits
