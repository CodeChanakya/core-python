"""Worked answers to exercises 2, 3 and 5."""
from collections import Counter, defaultdict
import itertools
import re


def anagram_groups(words):
    """Exercise 2: group words made of the same letters, e.g. listen and silent."""
    groups = defaultdict(list)
    for word in words:
        groups["".join(sorted(word.lower()))].append(word)
    return sorted((sorted(g) for g in groups.values() if len(g) > 1))


def top_per_letter(text):
    """Exercise 3: for each starting letter, the most common word (alphabetical on ties)."""
    counts = Counter(re.findall(r"[a-z']+", text.lower()))
    best = {}
    for word, count in sorted(counts.items()):
        letter = word[0]
        if letter not in best or count > best[letter][1]:
            best[letter] = (word, count)
    return dict(sorted(best.items()))


def sliding_sums(numbers, size):
    """Exercise 5: the sum of every window of `size` neighbouring numbers."""
    if size < 1:
        raise ValueError("size must be at least 1")
    windows = zip(*(itertools.islice(numbers, i, None) for i in range(size)))
    return [sum(window) for window in windows]
