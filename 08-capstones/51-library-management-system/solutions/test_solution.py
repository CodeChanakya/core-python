import pytest

from solution import RequestQueue, check_digit, fine_cents


@pytest.mark.parametrize("first12, digit", [("978013110362", 7), ("978030640615", 7), ("978000000000", 2), ("979000000000", 1)])
def test_check_digit(first12, digit):
    assert check_digit(first12) == digit


@pytest.mark.parametrize("bad", ["97801311036", "9780131103627", "97801311036a", ""])
def test_check_digit_needs_twelve_digits(bad):
    with pytest.raises(ValueError):
        check_digit(bad)


@pytest.mark.parametrize("days, fine", [(-3, 0), (0, 0), (1, 25), (10, 250), (40, 1000), (41, 1000)])
def test_fine_cents(days, fine):
    assert fine_cents(days) == fine


def test_fine_cents_with_other_rates():
    assert fine_cents(3, per_day=10, cap=25) == 25
    assert fine_cents(2, per_day=10, cap=25) == 20


def test_request_queue():
    queue = RequestQueue()
    assert (queue.add("a"), queue.add("b"), queue.add("c")) == (1, 2, 3)
    assert queue.position("b") == 2 and queue.position("z") is None and len(queue) == 3
    assert queue.pop() == "a" and queue.position("b") == 1
    queue.remove("c")
    queue.remove("nobody")
    assert len(queue) == 1


def test_request_queue_refuses_a_duplicate_and_an_empty_pop():
    queue = RequestQueue()
    queue.add("a")
    with pytest.raises(ValueError):
        queue.add("a")
    queue.pop()
    with pytest.raises(IndexError):
        queue.pop()
