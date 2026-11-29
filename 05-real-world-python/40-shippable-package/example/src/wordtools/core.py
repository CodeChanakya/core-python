"""The functions the package offers."""
import re

WORD = re.compile(r"[a-z0-9']+")


def words(text):
    """Lower-case words, with punctuation dropped."""
    return WORD.findall(text.lower())


def count_words(text):
    """(word, count) pairs, most common first, alphabetical when counts are equal."""
    counts = {}
    for word in words(text):
        counts[word] = counts.get(word, 0) + 1
    return sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))


def slugify(text):
    """'Hello, World!' -> 'hello-world'"""
    return "-".join(words(text))
