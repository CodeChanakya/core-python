"""The work itself. A plain function: it knows nothing about threads."""
from dataclasses import dataclass

PRICES = {"pen": 150, "book": 625, "lamp": 3499, "desk": 12000, "bag": 4500}     # cents
REGIONS = ["Central", "East", "Islands", "North", "South", "West"]
PRODUCTS = sorted(PRICES)


@dataclass(frozen=True)
class Report:
    region: str
    orders: int
    units: int
    revenue: int                   # cents
    top_product: str | None


def rows_for(region):
    """Made-up sales rows for a region: (product, units). The same every time."""
    if region not in REGIONS:
        raise ValueError(f"unknown region {region!r}")
    seed = len(region)
    return [(PRODUCTS[(i + seed) % len(PRODUCTS)], (i * 7 + seed) % 13 + 1) for i in range(20 + seed * 3)]


def build_report(region, rows=None):
    rows = rows_for(region) if rows is None else rows
    revenue_by_product = {}
    for product, units in rows:
        revenue_by_product[product] = revenue_by_product.get(product, 0) + units * PRICES[product]
    top = min(revenue_by_product, key=lambda name: (-revenue_by_product[name], name)) if revenue_by_product else None
    return Report(region, len(rows), sum(units for _, units in rows), sum(revenue_by_product.values()), top)
