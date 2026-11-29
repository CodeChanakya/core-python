import random
from datetime import date
from decimal import Decimal

import pytest

from pricing.cart import Cart, CartError
from pricing.checkout import TAX_RATES, checkout, default_region, shipping_cost
from pricing.discounts import Coupon, CouponError


def test_a_small_order_pays_shipping(small_cart, today):
    invoice = checkout(small_cart, region="CA", today=today)
    assert invoice.subtotal == Decimal("18.50")
    assert invoice.bulk == Decimal("0.00")
    assert invoice.tax == Decimal("1.34")             # 18.50 x 7.25% = 1.341625
    assert invoice.shipping == Decimal("5.99")
    assert invoice.total == Decimal("25.83")


def test_a_big_order_with_bulk_discount(big_cart, today):
    invoice = checkout(big_cart, region="CA", today=today)
    assert (invoice.subtotal, invoice.bulk, invoice.goods) == (Decimal("69.99"), Decimal("3.50"), Decimal("66.49"))
    assert (invoice.tax, invoice.shipping, invoice.total) == (Decimal("4.82"), Decimal("0.00"), Decimal("71.31"))


def test_a_percent_coupon_comes_after_the_bulk_discount(big_cart, today, save10):
    invoice = checkout(big_cart, region="CA", today=today, coupon=save10)
    assert invoice.coupon == Decimal("6.65")          # 10% of 66.49, not of 69.99
    assert invoice.coupon_code == "SAVE10"
    assert (invoice.goods, invoice.tax, invoice.total) == (Decimal("59.84"), Decimal("4.34"), Decimal("64.18"))


def test_an_amount_coupon(big_cart, today, five_off):
    assert checkout(big_cart, region="CA", today=today, coupon=five_off).total == Decimal("65.95")


def test_a_coupon_can_drop_the_order_below_free_shipping(today):
    cart = Cart()
    cart.add("X", "x", "52.00")
    invoice = checkout(cart, region="OR", today=today, coupon=Coupon("T", amount=Decimal("5.00")))
    assert (invoice.goods, invoice.shipping, invoice.total) == (Decimal("47.00"), Decimal("5.99"), Decimal("52.99"))


@pytest.mark.parametrize("region, tax, total", [
    ("CA", "7.25", "107.25"), ("NY", "4.00", "104.00"), ("TX", "6.25", "106.25"), ("OR", "0.00", "100.00"),
])
def test_tax_by_region(today, region, tax, total):
    cart = Cart()
    cart.add("DESK", "Small desk", "100.00")
    invoice = checkout(cart, region=region, today=today)
    assert (invoice.tax, invoice.total) == (Decimal(tax), Decimal(total))


def test_tax_is_rounded_once_on_the_whole_order_not_per_line(today):
    cart = Cart()
    for sku in ("A", "B", "C"):
        cart.add(sku, sku, "0.07")
    assert checkout(cart, region="CA", today=today).tax == Decimal("0.02")        # 0.21 x 7.25% = 0.0152


@pytest.mark.parametrize("goods, shipping", [
    ("0.00", "5.99"), ("49.99", "5.99"), ("50.00", "0.00"), ("50.01", "0.00"), ("500", "0.00"),
])
def test_shipping_threshold(goods, shipping):
    assert shipping_cost(Decimal(goods)) == Decimal(shipping)


def test_shipping_is_not_taxed(today):
    cart = Cart()
    cart.add("X", "x", "10.00")
    invoice = checkout(cart, region="NY", today=today)
    assert invoice.tax == Decimal("0.40")
    assert invoice.total == Decimal("16.39")


def test_an_empty_cart_cannot_be_checked_out(cart, today):
    with pytest.raises(CartError, match="empty cart"):
        checkout(cart, region="CA", today=today)


def test_an_unknown_region(small_cart, today):
    with pytest.raises(ValueError, match="unknown region 'ZZ'"):
        checkout(small_cart, region="ZZ", today=today)


def test_a_coupon_that_cannot_be_used_stops_the_checkout(small_cart, today, save10):
    with pytest.raises(CouponError, match="needs a spend"):       # 18.50 is below its 20.00 minimum
        checkout(small_cart, region="CA", today=today, coupon=save10)


def test_checking_out_does_not_change_the_cart(big_cart, today):
    before = (big_cart.subtotal, len(big_cart))
    checkout(big_cart, region="CA", today=today)
    assert (big_cart.subtotal, len(big_cart)) == before


def test_the_region_comes_from_the_environment(monkeypatch):
    monkeypatch.setenv("SHOP_REGION", "NY")
    assert default_region() == "NY"
    monkeypatch.delenv("SHOP_REGION")
    assert default_region() == "CA"


@pytest.mark.xfail(raises=TypeError, strict=True, reason="two coupons at once is not built yet")
def test_two_coupons_at_once(big_cart, today, save10, five_off):
    checkout(big_cart, region="CA", today=today, coupons=[save10, five_off])


@pytest.mark.slow
def test_the_invoice_always_adds_up():
    """500 random carts, always the same ones because the generator is seeded."""
    rng = random.Random(2026)
    for _ in range(500):
        cart = Cart()
        for number in range(rng.randint(1, 5)):
            cart.add(f"S{number}", "item", Decimal(rng.randint(0, 9999)) / 100, rng.randint(1, 15))
        coupon = rng.choice([None,
                             Coupon("P", percent=Decimal(rng.randint(1, 100))),
                             Coupon("A", amount=Decimal(rng.randint(1, 50)))])
        region = rng.choice(sorted(TAX_RATES))
        invoice = checkout(cart, region=region, today=date(2026, 6, 15), coupon=coupon)
        assert invoice.total == invoice.goods + invoice.tax + invoice.shipping
        assert invoice.goods == invoice.subtotal - invoice.bulk - invoice.coupon
        assert invoice.goods >= 0 and invoice.tax >= 0 and invoice.total >= invoice.goods
