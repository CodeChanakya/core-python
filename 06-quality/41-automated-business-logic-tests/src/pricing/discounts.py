"""Bulk discounts and coupons. Today's date is always passed in, so tests never depend on the clock."""
from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from .money import fmt, to_money

BULK_MIN = 10
BULK_PERCENT = Decimal("10")


class CouponError(ValueError):
    """A coupon cannot be used."""


def bulk_discount(line):
    """10% off a line when ten or more of the same item are bought."""
    if line.quantity >= BULK_MIN:
        return to_money(line.total * BULK_PERCENT / 100)
    return Decimal("0.00")


@dataclass(frozen=True)
class Coupon:
    code: str
    percent: Decimal | None = None
    amount: Decimal | None = None
    min_spend: Decimal = Decimal("0.00")
    expires: date | None = None

    def __post_init__(self):
        if (self.percent is None) == (self.amount is None):
            raise CouponError("a coupon needs exactly one of percent or amount")
        if self.percent is not None and not (0 < self.percent <= 100):
            raise CouponError("percent must be above 0 and at most 100")
        if self.amount is not None and self.amount <= 0:
            raise CouponError("amount must be above 0")


def coupon_discount(goods, coupon, today):
    """How much the coupon takes off `goods`. Raises CouponError when it cannot be used."""
    if coupon.expires is not None and today > coupon.expires:
        raise CouponError(f"coupon {coupon.code} expired on {coupon.expires.isoformat()}")
    if goods < coupon.min_spend:
        raise CouponError(f"coupon {coupon.code} needs a spend of {fmt(coupon.min_spend)}")
    if coupon.percent is not None:
        return to_money(goods * coupon.percent / 100)
    return min(to_money(coupon.amount), goods)
