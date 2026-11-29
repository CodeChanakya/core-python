"""Six small tools for working with text."""
import re


def slugify(title):
    """Turn a title into a web address piece: 'Hello, World!' -> 'hello-world'.

    Lower-case it, replace every run of characters that are not letters or
    digits with one dash, and trim dashes from the ends.
    """
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


def mask_email(email):
    """Hide the middle of the name part: 'priya.nair@example.com' -> 'p***@example.com'."""
    name, at, domain = email.partition("@")
    if not at or not name:
        return email
    return name[0] + "***" + at + domain


def clean_name(name):
    """Tidy a person's name: no extra spaces, each word capitalised.

    str.title() starts a new capital after every apostrophe, so "they're"
    becomes "They'Re". Each word is capitalised by hand instead.
    """
    words = name.split()
    return " ".join(word[:1].upper() + word[1:].lower() for word in words)


def word_count(text):
    """How many words are in the text? Any amount of white space separates words."""
    return len(text.split())


def is_palindrome(text):
    """Does the text read the same both ways, ignoring case, spaces and punctuation?"""
    letters = [ch.lower() for ch in text if ch.isalnum()]
    return letters == letters[::-1]


def format_receipt(items, width=34):
    """Lay out (name, quantity, price in paise) items as aligned receipt lines.

    Returns a list of lines: one per item, a rule, and the total.
    """
    lines = []
    total = 0
    for name, quantity, price in items:
        amount = quantity * price
        total += amount
        label = f"{name} x{quantity}"
        lines.append(f"{label:<{width - 10}}{_rupees(amount):>10}")
    lines.append("-" * width)
    lines.append(f"{'Total':<{width - 10}}{_rupees(total):>10}")
    return lines


def _rupees(paise):
    """Whole paise as rupees: 123456 -> '1,234.56'. The leading underscore says: for use in this file only."""
    whole, rest = divmod(paise, 100)
    return f"{whole:,}.{rest:02d}"
