from collections import Counter

import pytest

from pardata import tasks


@pytest.mark.parametrize("n, expected", [(-7, False), (0, False), (1, False), (2, True), (3, True), (4, False), (5, True), (9, False),
                                         (25, False), (49, False), (97, True), (7919, True), (7921, False), (104729, True)])
def test_is_prime(n, expected):
    assert tasks.is_prime(n) is expected


@pytest.mark.parametrize("limit, expected", [(2, 0), (3, 1), (10, 4), (100, 25), (1000, 168), (10_000, 1229)])
def test_count_primes_from_zero(limit, expected):
    assert tasks.count_primes((0, limit)) == expected


def test_count_primes_in_a_middle_range():
    assert tasks.count_primes((10, 20)) == 4              # 11 13 17 19
    assert tasks.count_primes((20, 20)) == 0


def test_count_words():
    assert tasks.count_words("The cat and THE hat, the end.") == Counter({"the": 3, "cat": 1, "and": 1, "hat": 1, "end": 1})
    assert tasks.count_words("don't stop") == Counter({"don't": 1, "stop": 1})
    assert tasks.count_words("") == Counter()
    assert tasks.count_words("123 !!! ---") == Counter()


def test_count_words_in_a_chunk_adds_the_documents():
    assert tasks.count_words_in_chunk(["a b", "b c", ""]) == Counter({"a": 1, "b": 2, "c": 1})


def test_a_function_that_fails_in_a_known_place():
    assert tasks.square_unless_three(4) == 16
    with pytest.raises(ValueError, match="three"):
        tasks.square_unless_three(3)


def test_bump_in_one_process():
    class Fake:
        value = 0

        def get_lock(self):
            import contextlib
            return contextlib.nullcontext()

    fake = Fake()
    tasks.bump(fake, 5)
    assert fake.value == 5
