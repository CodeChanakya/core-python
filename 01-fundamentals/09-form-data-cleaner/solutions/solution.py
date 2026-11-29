"""Worked answers to exercises 2, 4 and 6."""
from form_cleaner import to_float


def safe_int(text, default=None):
    """Exercise 2: an int, or `default` when the text is not a whole number."""
    try:
        return int(text)
    except ValueError:
        return default


def parse_money(text):
    """Exercise 4: '1,299.50' or ' 99 ' to a float. Commas are allowed as thousands separators."""
    return to_float(text.replace(",", ""))


def parse_list(text):
    """Exercise 6: '3, 5, x, 8' -> ([3, 5, 8], ['x']). Whole numbers and the bad pieces, in order."""
    numbers, bad = [], []
    for piece in text.split(","):
        piece = piece.strip()
        try:
            numbers.append(int(piece))
        except ValueError:
            bad.append(piece)
    return numbers, bad
