"""Worked answers to exercises 2, 4 and 5."""


def word_counts(text):
    """Exercise 2: how often each word appears, ignoring case and trailing punctuation."""
    counts = {}
    for word in text.lower().split():
        word = word.strip(".,!?;:")
        if word:
            counts[word] = counts.get(word, 0) + 1
    return counts


def invert(mapping):
    """Exercise 4: swap keys and values. Values that repeat are collected in a list."""
    result = {}
    for key, value in mapping.items():
        result.setdefault(value, []).append(key)
    return result


def most_common(counts):
    """Exercise 5: the key with the highest count; ties go to the key that comes first alphabetically."""
    if not counts:
        raise ValueError("no counts")
    return sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))[0][0]
