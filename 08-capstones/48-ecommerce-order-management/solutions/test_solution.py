import pytest

from solution import percent_of, reachable, three_for_two


@pytest.mark.parametrize("cents, percent, expected", [(1000, 10, 100), (1095, 10, 110), (1094, 10, 109), (1, 50, 1), (0, 10, 0), (999, 100, 999)])
def test_percent_of(cents, percent, expected):
    assert percent_of(cents, percent) == expected


@pytest.mark.parametrize("cents, percent", [(-1, 5), (5, -1), (5, 101)])
def test_percent_of_refuses(cents, percent):
    with pytest.raises(ValueError):
        percent_of(cents, percent)


@pytest.mark.parametrize("prices, off", [([], 0), ([500], 0), ([500, 600], 0), ([500, 600, 700], 500), ([100, 100, 100, 100], 100),
                                         ([300, 100, 200, 900, 800, 700], 100 + 700), ([5] * 7, 10)])
def test_three_for_two(prices, off):
    assert three_for_two(prices) == off


def test_three_for_two_does_not_change_its_input():
    prices = [3, 1, 2]
    three_for_two(prices)
    assert prices == [3, 1, 2]


TABLE = {"new": {"paid", "cancelled"}, "paid": {"shipped", "cancelled"}, "shipped": {"delivered"}, "delivered": set(), "cancelled": set()}


def test_reachable():
    assert reachable(TABLE, "new") == {"paid", "cancelled", "shipped", "delivered"}
    assert reachable(TABLE, "shipped") == {"delivered"}
    assert reachable(TABLE, "delivered") == set()
    assert reachable(TABLE, "unknown") == set()


def test_reachable_survives_a_loop():
    assert reachable({"a": {"b"}, "b": {"a"}}, "a") == {"a", "b"}
