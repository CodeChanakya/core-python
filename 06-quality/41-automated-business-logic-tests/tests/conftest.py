"""Fixtures here are available to every test in this folder, with no import."""
from datetime import date
from decimal import Decimal

import pytest

from pricing.cart import Cart
from pricing.discounts import Coupon


@pytest.fixture
def today():
    return date(2026, 6, 15)


@pytest.fixture
def cart():
    """A new, empty cart for every test, so tests never share state."""
    return Cart()


@pytest.fixture
def small_cart(cart):
    """4 pens and 2 notebooks: 6.00 + 12.50 = 18.50."""
    cart.add("PEN", "Gel pen", "1.50", 4)
    cart.add("BOOK", "Notebook", "6.25", 2)
    return cart


@pytest.fixture
def big_cart(cart):
    """A lamp and ten bulbs: 34.99 + 35.00 = 69.99, with a 3.50 bulk discount on the bulbs."""
    cart.add("LAMP", "Desk lamp", "34.99")
    cart.add("BULB", "Light bulb", "3.50", 10)
    return cart


@pytest.fixture
def save10():
    return Coupon("SAVE10", percent=Decimal("10"), min_spend=Decimal("20.00"), expires=date(2026, 12, 31))


@pytest.fixture
def five_off():
    return Coupon("FIVE", amount=Decimal("5.00"))


@pytest.fixture
def receipts(tmp_path):
    """A folder for receipts. Code after `yield` runs when the test is over."""
    folder = tmp_path / "receipts"
    yield folder
    assert not list(tmp_path.glob("*.tmp")), "a test left a temporary file behind"
