"""Electricity bill rules. All money is whole paise (an int), so nothing can drift."""

# (units in this slab, price per unit in paise). The last slab has no upper limit.
SLABS = [
    (100, 450),       # the first 100 units: 4.50 each
    (100, 650),       # the next 100:        6.50 each
    (200, 850),       # the next 200:        8.50 each
    (None, 1000),     # everything above 400: 10.00 each
]
FIXED_CHARGE = 5_000  # 50.00 a month, whatever you use
TAX_PERCENT = 5       # tax on energy charges


def energy_charge(units):
    """Charge for the units used, slab by slab.

    For each slab, work out how many of the units fall inside it:
    take the units above the slab's start, but no more than the slab's width.
    Units below the start give a negative number, so they are lifted to zero.
    """
    charge = 0
    start = 0
    for width, price in SLABS:
        above = max(units - start, 0)
        in_slab = above if width is None else min(above, width)
        charge += in_slab * price
        if width is not None:
            start += width
    return charge


def tax(charge):
    """Tax on a charge, rounded half up to a whole paisa, using whole numbers only."""
    return (charge * TAX_PERCENT * 2 + 100) // 200


def total_bill(units):
    """The amount to pay: energy charge, tax on it, and the fixed charge."""
    charge = energy_charge(units)
    return charge + tax(charge) + FIXED_CHARGE


def rupees(paise):
    """Show whole paise as rupees: 123456 -> '1,234.56'."""
    whole, rest = divmod(paise, 100)
    return f"{whole:,}.{rest:02d}"


def slab_of(units):
    """Which slab (1 to 4) does the last unit fall in? Zero units: 0."""
    slab = 0
    start = 0
    for number, (width, _) in enumerate(SLABS, 1):
        if units > start:
            slab = number
        if width is None:
            break
        start += width
    return slab
