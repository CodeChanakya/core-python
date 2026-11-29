"""Prints a salary slip, then shows how names and values behave."""
from salary import HRA_PERCENT, PF_PERCENT, TAX_PERCENT, gross_pay, hra, net_pay, provident_fund, tax


def money(amount):
    """Write a whole number of rupees with thousands separators: 50000 -> '50,000'."""
    return f"{amount:,}"


def slip_line(label, amount):
    """One line of the slip: the label on the left, the amount on the right."""
    return f"{label:<24}{money(amount):>12}"


def main():
    employee = "Asha Verma"
    basic = 50_000
    bonus = 5_000

    gross = gross_pay(basic, bonus)
    print(f"Salary slip for {employee}")
    print("-" * 36)
    print(slip_line("Basic pay", basic))
    print(slip_line(f"HRA ({HRA_PERCENT}% of basic)", hra(basic)))
    print(slip_line("Bonus", bonus))
    print(slip_line("Gross pay", gross))
    print(slip_line(f"PF ({PF_PERCENT}% of basic)", -provident_fund(basic)))
    print(slip_line(f"Tax ({TAX_PERCENT}% over 50,000)", -tax(gross)))
    print("-" * 36)
    print(slip_line("Net pay", net_pay(basic, bonus)))

    print()
    print("A name points at a value, and can be pointed somewhere else:")
    salary = 40_000
    print(f"  salary = {salary}")
    salary = salary + 5_000      # the right side is worked out first, then the name moves
    print(f"  salary = salary + 5_000  ->  {salary}")
    salary += 1_000              # the same thing, written shorter
    print(f"  salary += 1_000          ->  {salary}")

    print()
    print("Two names can point at the same value, and swapping needs no helper:")
    old_basic, new_basic = 40_000, 45_000
    print(f"  before: old_basic={old_basic} new_basic={new_basic}")
    old_basic, new_basic = new_basic, old_basic
    print(f"  after : old_basic={old_basic} new_basic={new_basic}")


if __name__ == "__main__":
    main()
