"""Calls every function with numbers you can check by hand."""
import tax


def main():
    print("Slab tax")
    for income in (250_000, 500_000, 800_000, 1_200_000):
        print(f"  income {income:>9,} -> tax {tax.slab_tax(income):>10,.2f}")
    print()

    print("GST")
    print("  default rate (18%):", tax.gst_amount(1000))
    print("  rate 5%, by position:", tax.gst_amount(1000, 5))
    print("  rate 12%, by name:", tax.gst_amount(price=1000, rate=12))
    print("  price with GST:", tax.price_with_gst(1000))
    base, gst = tax.split_gst(1180)
    print(f"  a bill of 1180 is {base} plus {gst} GST")
    print()

    print("Take-home pay")
    print("  gross 900000:", tax.net_pay(900_000))
    print("  with a 50000 bonus:", tax.net_pay(900_000, bonus=50_000))
    print("  with 100000 deductions:", tax.net_pay(900_000, deductions=100_000))
    print()

    print("Any number of arguments")
    print("  total tax of three incomes:", tax.total_tax(250_000, 500_000, 800_000))
    print("  ", tax.describe("Asha", city="Pune", age=34))
    print("  ", tax.describe("Dev"))
    print()

    print("Defaults that are safe")
    print("  first bill :", tax.add_to_bill("pen"))
    print("  second bill:", tax.add_to_bill("book"))
    print("  your own   :", tax.add_to_bill("ink", ["paper"]))
    print()

    print("A function that calls itself")
    print("  5! =", tax.factorial(5), "| 0! =", tax.factorial(0))


if __name__ == "__main__":
    main()
