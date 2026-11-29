"""A tour of Python's data types, and of why money is not stored in floats."""
from decimal import Decimal

from money import add_percent, format_paise, split_bill, to_paise, type_name


def main():
    print("The built-in types:")
    samples = [42, 3.14, "text", True, None, 2 + 3j, [1, 2], (1, 2), {1, 2}, {"a": 1}]
    for value in samples:
        print(f"  {value!r:<10} has type {type_name(value)}")

    print()
    print("Two small facts about types:")
    print(f"  True + True = {True + True}   (a bool is a kind of int)")
    print(f"  7 / 2 = {7 / 2}, 7 // 2 = {7 // 2}   (/ always gives a float)")

    print()
    print("The float problem:")
    print(f"  0.1 + 0.2        = {0.1 + 0.2}")
    print(f"  0.1 + 0.2 == 0.3 : {0.1 + 0.2 == 0.3}")
    print(f"  1.1 * 3          = {1.1 * 3}")
    running = 0.0
    for _ in range(100):
        running += 0.10
    print(f"  adding 0.10 a hundred times gives {running}")

    print()
    print("Fix 1, Decimal (exact decimal arithmetic, built from text):")
    print(f"  Decimal('0.1') + Decimal('0.2') = {Decimal('0.1') + Decimal('0.2')}")
    print(f"  Decimal(0.1) built from a float = {Decimal(0.1)}")

    print()
    print("Fix 2, whole paise (an int) for storage:")
    price = to_paise("19.99")
    print(f"  '19.99' -> {price} paise")
    print(f"  3 items  -> {format_paise(price * 3)} rupees")
    print(f"  '19.995' rounds half up to {to_paise('19.995')} paise")
    print(f"  add 18% GST to {format_paise(price)}: {format_paise(add_percent(price, 18))}")

    print()
    print("Splitting a bill of 1,000.00 between 3 people:")
    shares = split_bill(to_paise("1000.00"), 3)
    print("  shares:", ", ".join(format_paise(share) for share in shares))
    print(f"  they add up to {format_paise(sum(shares))}")


if __name__ == "__main__":
    main()
