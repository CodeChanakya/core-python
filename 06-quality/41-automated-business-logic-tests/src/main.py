"""The pricing engine in action. The tests are in tests/; run them with ./run.sh --test"""
from datetime import date
from decimal import Decimal

from pricing.cart import Cart, CartError
from pricing.checkout import checkout, shipping_cost
from pricing.discounts import Coupon, CouponError
from pricing.money import fmt, to_money
from pricing.receipt import render

TODAY = date(2026, 6, 15)


def main():
    print("1. Money is a Decimal, rounded half-up")
    print("   to_money('2.675')  :", to_money("2.675"), "(a float gives 2.67 here)")
    print("   to_money('10')     :", to_money("10"))
    try:
        to_money(19.99)
    except TypeError as error:
        print("   to_money(19.99)    :", error)
    print()

    cart = Cart()
    cart.add("LAMP", "Desk lamp", "34.99")
    cart.add("BULB", "Light bulb", "3.50", 10)
    cart.add("PEN", "Gel pen", "1.50", 2)
    cart.add("PEN", "Gel pen", "1.50", 2)
    print("2. A cart merges the same item")
    for line in cart.lines:
        print(f"   {line.sku:<5}{line.name:<12}{line.quantity:>3} x {line.unit_price:>6} = {line.total:>7}")
    print("   units:", len(cart), "| subtotal:", fmt(cart.subtotal))
    print()

    print("3. Checkout: bulk discount, no coupon, California")
    print(render(checkout(cart, region="CA", today=TODAY)))
    print()

    save10 = Coupon("SAVE10", percent=Decimal("10"), min_spend=Decimal("20.00"), expires=date(2026, 12, 31))
    print("4. The same cart with the SAVE10 coupon")
    print(render(checkout(cart, region="CA", today=TODAY, coupon=save10)))
    print()

    print("5. Coupons that cannot be used")
    old = Coupon("OLD", amount=Decimal("5.00"), expires=date(2026, 1, 31))
    big = Coupon("BIG", percent=Decimal("20"), min_spend=Decimal("500.00"))
    for coupon in (old, big):
        try:
            checkout(cart, region="CA", today=TODAY, coupon=coupon)
        except CouponError as error:
            print("   ", error)
    print()

    print("6. Free shipping starts at exactly 50.00")
    for price in ("49.99", "50.00"):
        print(f"   goods {price} -> shipping {shipping_cost(Decimal(price))}")
    print()

    print("7. The same 100.00 order in four regions")
    single = Cart()
    single.add("DESK", "Small desk", "100.00")
    for region in ("CA", "NY", "TX", "OR"):
        invoice = checkout(single, region=region, today=TODAY)
        print(f"   {region}: tax {invoice.tax:>5}  total {invoice.total:>6}")
    print()

    print("8. Mistakes are refused with a clear message")
    for label, action in [("empty cart", lambda: checkout(Cart(), region="CA", today=TODAY)),
                          ("quantity 0", lambda: Cart().add("X", "x", "1.00", 0)),
                          ("unknown region", lambda: checkout(single, region="ZZ", today=TODAY))]:
        try:
            action()
        except (CartError, ValueError) as error:
            print(f"   {label:<15}: {error}")


if __name__ == "__main__":
    main()
