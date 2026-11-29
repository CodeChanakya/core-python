"""Builds a small catalogue and asks it questions."""
from dataclasses import FrozenInstanceError

from catalogue import Catalogue, Category, Product, from_row, to_dict


def main():
    shop = Catalogue()
    rows = [
        {"name": "Python Basics", "price": "29.99", "category": "Books", "tags": "learning;python", "sku": "B-1"},
        {"name": "Wooden Train", "price": "15.50", "category": " toys ", "tags": "wood"},
        {"name": "Hammer", "price": "12.00", "category": "tools"},
        {"name": "Dark Chocolate", "price": "3.25", "category": "food", "tags": "sweet"},
        {"name": "Testing Handbook", "price": "35.00", "category": "books", "tags": "learning"},
    ]
    for row in rows:
        shop.add(from_row(row))

    print("1. A product is a small, fixed shape")
    book = shop.find("Python Basics")
    print("  ", book)
    print("   describe:", book.describe())
    print()

    print("2. It cannot be changed after creation")
    try:
        book.price_cents = 1
    except FrozenInstanceError:
        print("   assigning to a field raised FrozenInstanceError")
    cheaper = book.discounted(20)
    print("   discounted 20%:", cheaper.price, "| original still", book.price)
    print()

    print("3. Bad data is rejected when the product is created")
    bad = [
        ("negative price", lambda: Product(-5, "Oops", Category.TOYS)),
        ("empty name", lambda: Product(100, "  ", Category.TOYS)),
        ("price as text", lambda: Product("100", "Oops", Category.TOYS)),
        ("unknown category", lambda: from_row({"name": "Gizmo", "price": "1", "category": "gadgets"})),
    ]
    for label, make in bad:
        try:
            make()
        except (ValueError, TypeError) as error:
            print(f"   {label:16}-> {type(error).__name__}: {error}")
    print()

    print("4. Asking the catalogue")
    print("   books, cheapest first:", [p.name for p in shop.by_category(Category.BOOKS)])
    print("   under $15.00         :", [p.name for p in shop.cheaper_than(1500)])
    print("   tagged 'learning'    :", [p.name for p in shop.with_tag("learning")])
    print("   total value          :", f"${shop.total_value_cents() // 100}.{shop.total_value_cents() % 100:02d}")
    counts = shop.count_by_category()
    print("   per category         :", {c.value: counts[c] for c in sorted(counts, key=lambda c: c.value)})
    print("   find a missing name  :", shop.find("Unicorn"))
    print()

    print("5. Back to plain data")
    print("  ", to_dict(book))


if __name__ == "__main__":
    main()
