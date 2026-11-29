"""Counting and grouping words with collections and itertools."""
import itertools
import re
from collections import Counter, defaultdict, deque, namedtuple

WORD = re.compile(r"[a-z']+")
STOP_WORDS = frozenset({"the", "a", "an", "and", "of", "to", "in", "is", "it", "that", "on", "for"})

Entry = namedtuple("Entry", ["word", "count"])        # a tuple whose items also have names


def words(text):
    """Lower-case words only, with punctuation and numbers dropped."""
    return WORD.findall(text.lower())


def most_common(text, n=3, skip_stop_words=True):
    """The n most frequent words. Ties are broken alphabetically so the answer never varies."""
    counts = Counter(w for w in words(text) if not (skip_stop_words and w in STOP_WORDS))
    ordered = sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    return [Entry(word, count) for word, count in ordered[:n]]


def count_by_hand(text):
    """The same counting without Counter, to see what Counter saves."""
    counts = {}
    for word in words(text):
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1
    return counts


def group_by_first_letter(text):
    """defaultdict(set): a missing key starts as an empty set, so no 'if key not in' is needed."""
    groups = defaultdict(set)
    for word in words(text):
        groups[word[0]].add(word)
    return {letter: sorted(group) for letter, group in sorted(groups.items())}


def group_by_length(text):
    """itertools.groupby only joins NEIGHBOURS with the same key, so the data must be sorted first."""
    unique = sorted(set(words(text)), key=lambda w: (len(w), w))
    return {length: list(group) for length, group in itertools.groupby(unique, key=len)}


def word_pairs(text):
    """Neighbouring pairs, such as ('the', 'cat'), counted. pairwise needs Python 3.10 or newer."""
    pairs = Counter(itertools.pairwise(words(text)))
    ordered = sorted(pairs.items(), key=lambda item: (-item[1], item[0]))
    return [(" ".join(pair), count) for pair, count in ordered]


def last_words(text, n=3):
    """deque(maxlen=n) throws away old items by itself, so it only ever holds the last n."""
    recent = deque(maxlen=n)
    for word in words(text):
        recent.append(word)
    return list(recent)


def first_words(text, n=3):
    """islice takes the first n items from anything iterable, without building a whole list."""
    return list(itertools.islice(words(text), n))


def unique_in_order(text):
    """Each word once, in the order it first appears. A dict remembers insertion order."""
    return list(dict.fromkeys(words(text)))


def common_between(first, second):
    """Words in both texts, with the smaller of the two counts. Counter supports & (intersection)."""
    shared = Counter(words(first)) & Counter(words(second))
    return sorted(shared.items())


def compare_lengths(first, second):
    """zip_longest pairs two lists and fills the shorter with a value instead of stopping early."""
    return list(itertools.zip_longest(
        (len(w) for w in words(first)), (len(w) for w in words(second)), fillvalue=0))


def all_pairs_of(items):
    """Every way to choose two different items, ignoring order: 4 items give 6 pairs."""
    return list(itertools.combinations(items, 2))


def flatten_sentences(text):
    """chain joins several iterables into one. Here: all the words of every sentence."""
    sentences = [s for s in text.split(".") if s.strip()]
    return list(itertools.chain.from_iterable(words(s) for s in sentences))


def letter_histogram(text):
    """Letters (not spaces or punctuation) and their counts, most common first, alphabetical on ties."""
    counts = Counter(ch for ch in text.lower() if ch.isalpha())
    ordered = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    return ordered


def running_counts(text):
    """itertools.accumulate gives the total so far after each word: how the text grows."""
    return list(itertools.accumulate(1 for _ in words(text)))
