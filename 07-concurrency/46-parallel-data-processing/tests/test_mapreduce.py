from collections import Counter

import pytest

from pardata.corpus import VOCABULARY, make_corpus
from pardata.mapreduce import chunked, merge_counters, serial_word_count, split_range, top


@pytest.mark.parametrize("items, size, expected", [
    ("abcde", 2, [["a", "b"], ["c", "d"], ["e"]]),
    ("abcd", 2, [["a", "b"], ["c", "d"]]),
    ("abc", 10, [["a", "b", "c"]]),
    ("", 3, []),
    ("abc", 1, [["a"], ["b"], ["c"]]),
])
def test_chunked(items, size, expected):
    assert list(chunked(items, size)) == expected


def test_chunked_works_on_a_generator_and_keeps_every_item():
    numbers = (n for n in range(23))
    chunks = list(chunked(numbers, 5))
    assert [len(c) for c in chunks] == [5, 5, 5, 5, 3]
    assert [n for chunk in chunks for n in chunk] == list(range(23))


def test_chunked_needs_a_positive_size():
    with pytest.raises(ValueError, match="at least 1"):
        list(chunked([1], 0))


@pytest.mark.parametrize("limit, parts", [(10, 3), (100, 7), (7, 7), (7, 20), (1, 1), (1000, 1), (1001, 8)])
def test_split_range_covers_everything_exactly_once(limit, parts):
    ranges = split_range(limit, parts)
    assert ranges[0][0] == 0 and ranges[-1][1] == limit
    assert all(end == next_start for (_, end), (next_start, _) in zip(ranges, ranges[1:], strict=False))
    sizes = [end - start for start, end in ranges]
    assert sum(sizes) == limit
    assert max(sizes) - min(sizes) <= 1                   # no range is more than one item bigger than another
    assert len(ranges) == min(parts, limit)


@pytest.mark.parametrize("limit", [0, -5])
def test_split_range_of_nothing(limit):
    assert split_range(limit, 4) == []


def test_merge_counters():
    merged = merge_counters([Counter("aab"), Counter("bcc"), Counter()])
    assert merged == Counter({"a": 2, "b": 2, "c": 2})
    assert merge_counters([]) == Counter()


def test_merging_in_any_order_gives_the_same_answer():
    parts = [Counter("aab"), Counter("bcc"), Counter("abc")]
    assert merge_counters(parts) == merge_counters(reversed(parts))


def test_top_breaks_ties_alphabetically():
    counts = Counter({"pear": 3, "apple": 3, "fig": 5, "kiwi": 1})
    assert top(counts, 3) == [("fig", 5), ("apple", 3), ("pear", 3)]
    assert top(counts, 0) == []
    assert top(counts, -1) == []
    assert len(top(counts, 99)) == 4


def test_the_corpus_is_always_the_same():
    assert make_corpus(3, 6) == make_corpus(3, 6)
    assert make_corpus(3, 6) != make_corpus(3, 6, seed=2)


def test_the_corpus_has_the_shape_asked_for():
    corpus = make_corpus(10, 50)
    assert len(corpus) == 10
    assert all(len(text.split()) == 50 for text in corpus)
    assert all(word in VOCABULARY for text in corpus for word in text.split())


def test_the_corpus_is_skewed_towards_common_words():
    counts = serial_word_count(make_corpus(20, 500))
    ranked = [word for word, _ in top(counts, len(VOCABULARY))]
    assert ranked.index("the") < 5
    assert counts[ranked[0]] > 5 * counts[ranked[-1]]
