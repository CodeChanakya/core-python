"""Worked answers to exercises 1, 3 and 5."""


def first_duplicate(items):
    """Exercise 1: the first item that has already been seen, or None."""
    seen = set()
    for item in items:
        if item in seen:
            return item
        seen.add(item)
    return None


def common_to_all(lists):
    """Exercise 3: the items that appear in every list, as a sorted list."""
    if not lists:
        return []
    result = set(lists[0])
    for items in lists[1:]:
        result &= set(items)
    return sorted(result)


def is_pangram(text):
    """Exercise 5: True when the text uses every letter a to z at least once."""
    letters = {ch for ch in text.lower() if "a" <= ch <= "z"}
    return len(letters) == 26
