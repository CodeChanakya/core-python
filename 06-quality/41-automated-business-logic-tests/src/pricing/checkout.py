"""Checkout puts the rules in a fixed order:
   1. bulk discounts   2. coupon   3. tax on the discounted goods (shipping is not taxed)   4. shipping
"""
import os
from dataclasses import dataclass
from decimal import Decimal

from .cart import CartError
from .discounts import bulk_discount, coupon_discount
from .money import to_money

TAX_RATES = {"CA": Decimal("0.0725"), "NY": Decimal("0.04"), "TX": Decimal("0.0625"), "OR": Decimal("0")}
FREE_SHIPPING_FROM = Decimal("50.00")
SHIPPING = Decimal("5.99")


@dataclass(frozen=True)
class Invoice:
    region: str
    subtotal: Decimal
    bulk: Decimal
    coupon_code: str | None
    coupon: Decimal
    goods: Decimal
    tax: Decimal
    shipping: Decimal
    total: Decimal


def default_region():
    """The region from the SHOP_REGION environment variable, or CA."""
    return os.environ.get("SHOP_REGION", "CA")


def shipping_cost(goods):
    return Decimal("0.00") if goods >= FREE_SHIPPING_FROM else SHIPPING


def checkout(cart, *, region, today, coupon=None):
    if cart.is_empty:
        raise CartError("cannot check out an empty cart")
    if region not in TAX_RATES:
        raise ValueError(f"unknown region {region!r}")
    subtotal = cart.subtotal
    bulk = sum((bulk_discount(line) for line in cart.lines), Decimal("0.00"))
    after_bulk = subtotal - bulk
    coupon_off = coupon_discount(after_bulk, coupon, today) if coupon else Decimal("0.00")
    goods = after_bulk - coupon_off
    tax = to_money(goods * TAX_RATES[region])
    shipping = shipping_cost(goods)
    return Invoice(region, subtotal, bulk, coupon.code if coupon else None, coupon_off,
                   goods, tax, shipping, goods + tax + shipping)
