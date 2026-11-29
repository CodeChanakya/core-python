from datetime import date
from decimal import Decimal

import pytest

from pricing.cart import Line
from pricing.discounts import Coupon, CouponError, bulk_discount, coupon_discount


def line(quantity, price="3.50"):
    return Line("X", "x", Decimal(price), quantity)


@pytest.mark.parametrize("quantity, expected", [(1, "0.00"), (9, "0.00"), (10, "3.50"), (11, "3.85"), (100, "35.00")],
                         ids=["one", "just-below", "exactly-ten", "eleven", "hundred"])
def test_bulk_discount(quantity, expected):
    assert bulk_discount(line(quantity)) == Decimal(expected)


def test_a_percent_coupon(today):
    coupon = Coupon("P", percent=Decimal("15"))
    assert coupon_discount(Decimal("40.00"), coupon, today) == Decimal("6.00")


def test_percent_rounds_half_up(today):
    coupon = Coupon("P", percent=Decimal("10"))
    assert coupon_discount(Decimal("0.25"), coupon, today) == Decimal("0.03")      # 0.025 -> 0.03


def test_an_amount_coupon(today, five_off):
    assert coupon_discount(Decimal("40.00"), five_off, today) == Decimal("5.00")


def test_an_amount_never_goes_below_zero(today, five_off):
    assert coupon_discount(Decimal("3.00"), five_off, today) == Decimal("3.00")


@pytest.mark.parametrize("today, ok", [
    (date(2026, 12, 30), True), (date(2026, 12, 31), True), (date(2027, 1, 1), False), (date(2030, 1, 1), False),
], ids=["day-before", "last-day", "day-after", "years-later"])
def test_the_expiry_date(save10, today, ok):
    if ok:
        assert coupon_discount(Decimal("100.00"), save10, today) == Decimal("10.00")
    else:
        with pytest.raises(CouponError, match="expired on 2026-12-31"):
            coupon_discount(Decimal("100.00"), save10, today)


def test_the_minimum_spend(today, save10):
    assert coupon_discount(Decimal("20.00"), save10, today) == Decimal("2.00")
    with pytest.raises(CouponError, match=r"needs a spend of \$20.00"):
        coupon_discount(Decimal("19.99"), save10, today)


def test_a_coupon_without_an_expiry_never_expires():
    forever = Coupon("F", amount=Decimal("1.00"))
    assert coupon_discount(Decimal("5.00"), forever, date(2999, 1, 1)) == Decimal("1.00")


@pytest.mark.parametrize("kwargs, message", [
    ({}, "exactly one"),
    ({"percent": Decimal("10"), "amount": Decimal("5")}, "exactly one"),
    ({"percent": Decimal("0")}, "above 0"),
    ({"percent": Decimal("101")}, "at most 100"),
    ({"amount": Decimal("0")}, "above 0"),
    ({"amount": Decimal("-1")}, "above 0"),
])
def test_a_badly_built_coupon(kwargs, message):
    with pytest.raises(CouponError, match=message):
        Coupon("BAD", **kwargs)


def test_a_hundred_percent_coupon_is_allowed(today):
    assert coupon_discount(Decimal("12.34"), Coupon("ALL", percent=Decimal("100")), today) == Decimal("12.34")
