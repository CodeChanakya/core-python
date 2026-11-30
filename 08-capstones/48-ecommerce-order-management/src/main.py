"""Eight demos of the shop. Everything printed is the same on every run."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from shop import (BulkDiscount, Catalog, Customer, CouponOff, FreeShippingOver, InvalidTransition, OrderService,
                  PaymentMismatch, Product, ShopError, Status, TierDiscount, percent_of)


def money(cents):
    return f"{cents // 100}.{cents % 100:02d}"


def make_shop(events=None):
    catalog = Catalog()
    for sku, name, price, stock in [("KB-1", "Keyboard", 4999, 10), ("MS-2", "Mouse", 1999, 25),
                                    ("CB-3", "Cable", 599, 100), ("MN-4", "Monitor", 15999, 3)]:
        catalog.add(Product(sku, name, price), stock)
    discounts = [BulkDiscount(10, 10), TierDiscount({"silver": 5, "gold": 10}), CouponOff("WELCOME5", 500, 5000)]
    return OrderService(catalog, discounts, FreeShippingOver(7500, 499), listeners=[events.append] if events is not None else [])


def show_quote(order):
    quote = order.quote
    print(f"   {order.id} for {order.customer.name} ({order.customer.tier})")
    for line in order.lines:
        print(f"     {line.qty:>3} x {line.name:<9}{money(line.unit_cents):>8} = {money(line.total_cents):>8}")
    print(f"     subtotal{money(quote.subtotal_cents):>29}")
    for name, cents in quote.discounts:
        print(f"     - {name:<24}{money(cents):>9}")
    print(f"     shipping{money(quote.shipping_cents):>29}")
    print(f"     TOTAL{money(quote.total_cents):>32}")


def main():
    events = []
    shop = make_shop(events)
    asha, ravi = Customer("Asha", "gold"), Customer("Ravi")

    print("1. A quote with three discounts (each looks at the original prices)")
    first = shop.place_order(asha, [("CB-3", 10), ("KB-1", 1)])
    show_quote(first)
    print("   rounding is half up, in whole cents: 10% of 10.99 =", money(percent_of(1099, 10)))
    print()

    print("2. A small basket pays for delivery; a big one does not")
    small = shop.place_order(ravi, [("CB-3", 2)])
    show_quote(small)
    print()

    print("3. Placing an order reserved the stock")
    print("   cables left:", shop.catalog.available("CB-3"), "(100 - 10 - 2) | keyboards left:", shop.catalog.available("KB-1"))
    print()

    print("4. Selling more than there is: nothing at all is reserved")
    try:
        shop.place_order(ravi, [("MS-2", 5), ("MN-4", 4)])
    except ShopError as error:
        print("   refused:", error)
    print("   mice left:", shop.catalog.available("MS-2"), "| monitors left:", shop.catalog.available("MN-4"))
    print()

    print("5. The whole life cycle")
    shop.pay(first.id, first.quote.total_cents)
    shop.ship(first.id)
    shop.deliver(first.id)
    print("   ", " -> ".join(status.value for status in first.history))
    print()

    print("6. Moves that are not allowed")
    for label, action in [("pay the wrong amount", lambda: shop.pay(small.id, 1)),
                          ("ship before paying", lambda: shop.ship(small.id)),
                          ("cancel a delivered order", lambda: shop.cancel(first.id))]:
        try:
            action()
        except (InvalidTransition, PaymentMismatch) as error:
            print(f"   {label:<26}-> {type(error).__name__}: {error}")
    print()

    print("7. Cancelling a paid order refunds it and puts the stock back")
    shop.pay(small.id, small.quote.total_cents)
    refund = shop.cancel(small.id)
    print("   refund:", money(refund), "| cables left:", shop.catalog.available("CB-3"), "| status:", small.status.value)
    print()

    print("8. Events heard by a listener, and the money kept")
    for event in events:
        old = event.old.value if event.old else "-"
        print(f"   {event.order_id}: {old:<10}-> {event.new.value}")
    print("   revenue:", money(shop.revenue_cents()), "| delivered orders:", len(shop.in_status(Status.DELIVERED)))


if __name__ == "__main__":
    main()
