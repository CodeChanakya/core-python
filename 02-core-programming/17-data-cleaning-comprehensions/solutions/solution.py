"""Worked answers to exercises 1, 3 and 5."""


def only_digits(text):
    """Exercise 1: keep the digits of a text as a string. '07-24 x' -> '0724'."""
    return "".join(ch for ch in text if ch.isdigit())


def group_by_length(words):
    """Exercise 3: {length: [words of that length]}, with each list in the input order."""
    groups = {length: [] for length in {len(word) for word in words}}
    for word in words:
        groups[len(word)].append(word)
    return groups


def pairs_that_sum(numbers, target):
    """Exercise 5: every pair (a, b) with a before b in the list and a + b equal to target."""
    return [(a, b)
            for i, a in enumerate(numbers)
            for b in numbers[i + 1:]
            if a + b == target]
