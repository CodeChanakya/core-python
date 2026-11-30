import pytest

from shop import (BulkDiscount, CouponOff, Customer, FlatShipping, FreeShippingOver, Line, TierDiscount, percent_of,
                  price_order)

GOLD, PLAIN = Customer("Asha", "gold"), Customer("Ravi")


def lines(*pairs):
    return [Line(f"S{index}", f"Item{index}", unit, qty) for index, (unit, qty) in enumerate(pairs)]


@pytest.mark.parametrize("cents, percent, expected", [(1000, 10, 100), (1099, 10, 110), (1094, 10, 109), (1095, 10, 110), (1, 50, 1),
                                                      (0, 50, 0), (999, 0, 0), (999, 100, 999), (333, 33, 110), (5, 10, 1)])
def test_percent_of_rounds_half_up(cents, percent, expected):
    assert percent_of(cents, percent) == expected


@pytest.mark.parametrize("cents, percent", [(-1, 10), (100, -1), (100, 101)])
def test_percent_of_refuses_nonsense(cents, percent):
    with pytest.raises(ValueError):
        percent_of(cents, percent)


def test_no_rules_no_shipping():
    quote = price_order(lines((500, 2)), PLAIN)
    assert (quote.subtotal_cents, quote.discounts, quote.shipping_cents, quote.total_cents) == (1000, (), 0, 1000)


def test_bulk_discount_only_hits_lines_that_qualify():
    rule = BulkDiscount(10, 10)
    assert rule.amount(lines((100, 10), (1000, 9)), PLAIN, 10_000) == 100
    assert rule.amount(lines((100, 9)), PLAIN, 900) == 0
    assert rule.amount(lines((100, 10), (200, 20)), PLAIN, 5_000) == 100 + 400


@pytest.mark.parametrize("customer, off", [(GOLD, 1000), (Customer("S", "silver"), 500), (PLAIN, 0)])
def test_tier_discount(customer, off):
    assert TierDiscount({"silver": 5, "gold": 10}).amount([], customer, 10_000) == off


@pytest.mark.parametrize("subtotal, off", [(4_999, 0), (5_000, 500), (9_000, 500)])
def test_coupon_needs_its_minimum_spend(subtotal, off):
    assert CouponOff("X", 500, 5_000).amount([], PLAIN, subtotal) == off


@pytest.mark.parametrize("amount, cost", [(0, 500), (7_499, 500), (7_500, 0), (90_000, 0)])
def test_free_shipping_over(amount, cost):
    assert FreeShippingOver(7_500, 500).cost(amount) == cost


def test_flat_shipping():
    assert FlatShipping(300).cost(1) == FlatShipping(300).cost(10**6) == 300


def test_discounts_stack_and_each_looks_at_the_original_price():
    basket = lines((600, 10), (5000, 1))                       # subtotal 11000
    quote = price_order(basket, GOLD, [BulkDiscount(10, 10), TierDiscount({"gold": 10}), CouponOff("C", 500, 5000)])
    assert quote.subtotal_cents == 11_000
    assert quote.discounts == (("bulk 10% on 10+", 600), ("loyalty", 1100), ("coupon C", 500))
    assert quote.total_cents == 11_000 - 2_200


def test_the_order_of_the_rules_does_not_change_the_total():
    basket = lines((600, 10), (5000, 1))
    rules = [BulkDiscount(10, 10), TierDiscount({"gold": 10}), CouponOff("C", 500, 5000)]
    assert price_order(basket, GOLD, rules).total_cents == price_order(basket, GOLD, rules[::-1]).total_cents


def test_discounts_can_never_make_the_goods_cost_less_than_nothing():
    quote = price_order(lines((1000, 1)), GOLD, [CouponOff("A", 800), CouponOff("B", 800), CouponOff("C", 800)])
    assert quote.discounts == (("coupon A", 800), ("coupon B", 200))
    assert quote.total_cents == 0


def test_a_rule_that_gives_nothing_is_not_listed():
    quote = price_order(lines((100, 1)), PLAIN, [TierDiscount({"gold": 10}), BulkDiscount(10, 10)])
    assert quote.discounts == ()


def test_shipping_is_decided_after_the_discounts():
    basket = lines((7_600, 1))                                  # 76.00: over the free-shipping line before the coupon
    shipping = FreeShippingOver(7_500, 500)
    assert price_order(basket, PLAIN, [], shipping).shipping_cents == 0
    assert price_order(basket, PLAIN, [CouponOff("C", 500)], shipping).shipping_cents == 500


def test_the_total_is_goods_plus_shipping():
    quote = price_order(lines((1000, 2)), PLAIN, [CouponOff("C", 300)], FlatShipping(450))
    assert quote.total_cents == 2000 - 300 + 450


def test_an_empty_basket_pays_no_shipping():
    assert price_order([], PLAIN, [], FlatShipping(450)).total_cents == 0
