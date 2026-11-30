import pytest

from solution import chunked, count_evens_shared, parallel_sum_of_squares


def test_chunked():
    assert list(chunked(range(5), 2)) == [[0, 1], [2, 3], [4]]
    assert list(chunked([], 3)) == []
    assert list(chunked("abc", 3)) == [["a", "b", "c"]]


def test_chunked_needs_a_positive_size():
    with pytest.raises(ValueError):
        list(chunked([1], 0))


def test_parallel_sum_of_squares_equals_the_plain_sum():
    numbers = list(range(1, 501))
    assert parallel_sum_of_squares(numbers, processes=2, chunk_size=60) == sum(n * n for n in numbers)


def test_parallel_sum_of_squares_of_nothing():
    assert parallel_sum_of_squares([], processes=2) == 0


@pytest.mark.parametrize("processes", [1, 2, 3, 5])
def test_the_shared_counter_is_exact(processes):
    assert count_evens_shared(range(100), processes) == 50


def test_every_number_is_counted_when_the_split_is_uneven():
    assert count_evens_shared([2, 4, 6, 8, 10, 12, 14], processes=3) == 7
    assert count_evens_shared([], processes=3) == 0
