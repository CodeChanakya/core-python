"""An operator tour, then three electricity bills."""
from bill import FIXED_CHARGE, energy_charge, rupees, slab_of, tax, total_bill


def operator_tour():
    """Pairs of (expression, result). Each result is worked out by Python, not typed in."""
    return [
        ("7 + 2, 7 - 2, 7 * 2", (7 + 2, 7 - 2, 7 * 2)),
        ("7 / 2", 7 / 2),
        ("7 // 2", 7 // 2),
        ("-7 // 2", -7 // 2),
        ("7 % 3", 7 % 3),
        ("-7 % 3", -7 % 3),
        ("divmod(17, 5)", divmod(17, 5)),
        ("2 ** 10", 2 ** 10),
        ("2 + 3 * 4", 2 + 3 * 4),
        ("(2 + 3) * 4", (2 + 3) * 4),
        ("-2 ** 2", -2 ** 2),
        ("5 == 5.0", 5 == 5.0),
        ("1 < 5 < 10", 1 < 5 < 10),
        ("not (3 > 2)", not (3 > 2)),
        ("0 or 'default'", 0 or "default"),
        ("'a' and 'b'", "a" and "b"),
        ("3 in [1, 2, 3]", 3 in [1, 2, 3]),
    ]


def main():
    print("Operators, and what Python answers:")
    for expression, result in operator_tour():
        print(f"  {expression:<22} -> {result}")

    print()
    print("Bills, slab by slab:")
    print(f"  {'Units':>5}  {'Slab':>4}  {'Energy':>10}  {'Tax':>8}  {'Fixed':>8}  {'To pay':>10}")
    for units in (0, 80, 100, 250, 520):
        charge = energy_charge(units)
        print(f"  {units:>5}  {slab_of(units):>4}  {rupees(charge):>10}  {rupees(tax(charge)):>8}  "
              f"{rupees(FIXED_CHARGE):>8}  {rupees(total_bill(units)):>10}")

    print()
    print("Running total with +=, as a meter reading comes in:")
    total = 0
    for reading in (30, 45, 60):
        total += reading
        print(f"  +{reading} units -> {total} units so far")


if __name__ == "__main__":
    main()
