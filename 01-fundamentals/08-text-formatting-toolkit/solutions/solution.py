"""Worked answers to exercises 2, 4 and 6."""


def initials(name):
    """Exercise 2: 'asha kumari verma' -> 'A.K.V.'"""
    return "".join(word[0].upper() + "." for word in name.split())


def truncate(text, limit):
    """Exercise 4: cut long text to `limit` characters, ending in '...' when something was cut."""
    if len(text) <= limit:
        return text
    return text[: max(limit - 3, 0)] + "..."


def caesar(text, shift):
    """Exercise 6: shift each letter along the alphabet; leave everything else alone."""
    result = []
    for ch in text:
        if ch.isascii() and ch.isalpha():
            base = ord("A") if ch.isupper() else ord("a")
            result.append(chr((ord(ch) - base + shift) % 26 + base))
        else:
            result.append(ch)
    return "".join(result)
