from decimal import Decimal

import pytest

from pricing.cart import CartError


def test_a_new_cart_is_empty(cart):
    assert cart.is_empty
    assert len(cart) == 0
    assert cart.subtotal == Decimal("0.00")
    assert cart.lines == []


def test_adding_makes_a_line(cart):
    cart.add("PEN", "Gel pen", "1.50", 3)
    (line,) = cart.lines
    assert (line.sku, line.quantity, line.unit_price, line.total) == ("PEN", 3, Decimal("1.50"), Decimal("4.50"))


def test_the_default_quantity_is_one(cart):
    cart.add("PEN", "Gel pen", "1.50")
    assert len(cart) == 1


def test_the_same_sku_is_merged(cart):
    cart.add("PEN", "Gel pen", "1.50", 2)
    cart.add("PEN", "Gel pen", "1.50", 3)
    assert [(line.sku, line.quantity) for line in cart.lines] == [("PEN", 5)]


def test_the_same_sku_at_another_price_is_refused(cart):
    cart.add("PEN", "Gel pen", "1.50")
    with pytest.raises(CartError, match="already in the cart at 1.50"):
        cart.add("PEN", "Gel pen", "1.75")


def test_lines_are_sorted_by_sku(small_cart):
    assert [line.sku for line in small_cart.lines] == ["BOOK", "PEN"]


def test_subtotal_and_units(small_cart):
    assert small_cart.subtotal == Decimal("18.50")
    assert len(small_cart) == 6


@pytest.mark.parametrize("quantity", [0, -1, 1.5, "2", True, None])
def test_bad_quantities(cart, quantity):
    with pytest.raises(CartError, match="whole number"):
        cart.add("PEN", "Gel pen", "1.50", quantity)


def test_a_negative_price_is_refused(cart):
    with pytest.raises(CartError, match="negative"):
        cart.add("PEN", "Gel pen", "-1.00")


def test_a_free_item_is_allowed(cart):
    cart.add("GIFT", "Free gift", "0")
    assert cart.subtotal == Decimal("0.00")
    assert not cart.is_empty


def test_remove_a_whole_line(small_cart):
    small_cart.remove("PEN")
    assert [line.sku for line in small_cart.lines] == ["BOOK"]


def test_remove_some_units(small_cart):
    small_cart.remove("PEN", 3)
    assert {line.sku: line.quantity for line in small_cart.lines} == {"PEN": 1, "BOOK": 2}


def test_removing_every_unit_removes_the_line(small_cart):
    small_cart.remove("PEN", 4)
    assert [line.sku for line in small_cart.lines] == ["BOOK"]


@pytest.mark.parametrize("sku, quantity, message", [
    ("NOPE", None, "not in the cart"),
    ("PEN", 5, "only 4 in the cart"),
    ("PEN", 0, "cannot remove 0"),
    ("PEN", -2, "cannot remove -2"),
])
def test_bad_removals(small_cart, sku, quantity, message):
    with pytest.raises(CartError, match=message):
        small_cart.remove(sku, quantity)
    assert len(small_cart) == 6          # a refused removal changes nothing


def test_each_test_gets_its_own_cart(cart):
    """If fixtures were shared, the earlier tests would have left items behind."""
    assert cart.is_empty
