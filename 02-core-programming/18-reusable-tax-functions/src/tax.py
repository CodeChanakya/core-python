"""A small toolbox of tax and pay functions. The rates are for teaching only, not real tax law."""

# (upper limit of the slab, rate in percent). The last slab has no upper limit.
SLABS = [
    (300_000, 0),
    (700_000, 5),
    (1_000_000, 10),
    (float("inf"), 20),
]


def slab_tax(income, slabs=SLABS):
    """Income tax by slab: each part of the income is taxed at the rate of its own slab."""
    if income < 0:
        raise ValueError("income cannot be negative")
    tax = 0.0
    lower = 0
    for upper, rate in slabs:
        if income <= lower:
            break
        taxable_here = min(income, upper) - lower
        tax += taxable_here * rate / 100
        lower = upper
    return round(tax, 2)


def gst_amount(price, rate=18):
    """The GST on a price. `rate=18` is a default: callers may leave it out."""
    return round(price * rate / 100, 2)


def price_with_gst(price, rate=18):
    """The price plus its GST."""
    return round(price + gst_amount(price, rate), 2)


def split_gst(total, rate=18):
    """A bill that already includes GST, split back into (base price, GST). Returns a tuple."""
    base = round(total * 100 / (100 + rate), 2)
    return base, round(total - base, 2)


def net_pay(gross, *, bonus=0, deductions=0):
    """Take-home pay after tax. The * means bonus and deductions MUST be named when you call:
    net_pay(900000, bonus=50000) is accepted, net_pay(900000, 50000) is not."""
    taxable = gross + bonus - deductions
    return round(taxable - slab_tax(taxable), 2)


def total_tax(*incomes):
    """Any number of incomes: *incomes collects them into a tuple."""
    return round(sum(slab_tax(income) for income in incomes), 2)


def describe(name, **details):
    """Any number of name=value extras: **details collects them into a dict."""
    parts = [f"{key}={details[key]}" for key in sorted(details)]
    return f"{name}: " + ", ".join(parts) if parts else f"{name}: (no details)"


def add_to_bill(item, bill=None):
    """Add an item to a bill. The default is None, never [], because a default list would be shared by every call."""
    if bill is None:
        bill = []
    bill.append(item)
    return bill


def factorial(n):
    """n! written as a function that calls itself. Every recursive function needs a way to stop."""
    if n < 0:
        raise ValueError("factorial is not defined for negative numbers")
    if n <= 1:
        return 1
    return n * factorial(n - 1)
