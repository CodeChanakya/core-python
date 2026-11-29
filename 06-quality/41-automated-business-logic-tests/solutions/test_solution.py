from decimal import Decimal

import pytest

from solution import latest_receipt, loyalty_discount, split_evenly


@pytest.mark.parametrize("points, expected", [(0, "0.00"), (99, "0.00"), (100, "5.00"), (499, "5.00"), (500, "10.00"), (9000, "10.00")])
def test_loyalty_tiers(points, expected):
    assert loyalty_discount("100.00", points) == Decimal(expected)


def test_loyalty_rounds_half_up():
    assert loyalty_discount("0.50", 100) == Decimal("0.03")        # 0.025


def test_negative_points():
    with pytest.raises(ValueError, match="negative"):
        loyalty_discount("10.00", -1)


@pytest.fixture
def folder(tmp_path):
    for number in (3, 12, 7):
        (tmp_path / f"receipt-{number:04d}.txt").write_text("x", encoding="utf-8")
    (tmp_path / "notes.txt").write_text("not a receipt", encoding="utf-8")
    return tmp_path


def test_latest_receipt(folder):
    assert latest_receipt(folder) == "receipt-0012.txt"


def test_latest_receipt_in_an_empty_folder(tmp_path):
    assert latest_receipt(tmp_path) is None


@pytest.mark.parametrize("total, people", [("10.00", 3), ("10.00", 4), ("0.01", 2), ("100", 7), ("0.00", 5), ("99.99", 1)])
def test_split_adds_up_exactly(total, people):
    parts = split_evenly(total, people)
    assert len(parts) == people
    assert sum(parts) == Decimal(total)
    assert max(parts) - min(parts) <= Decimal("0.01")
    assert parts == sorted(parts, reverse=True)


def test_split_example():
    assert split_evenly("10.00", 3) == [Decimal("3.34"), Decimal("3.33"), Decimal("3.33")]


def test_split_needs_a_person():
    with pytest.raises(ValueError, match="at least 1"):
        split_evenly("10.00", 0)
