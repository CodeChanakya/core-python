"""Strategies: small objects that all answer the same question, so the engine can mix them freely.

A discount strategy has `name` and `amount(lines, customer, subtotal_cents) -> cents off`.
A shipping strategy has `cost(amount_after_discounts_cents) -> cents`.
"""
from .models import Quote


def percent_of(cents, percent):
    """percent% of an amount, rounded half up, using whole numbers only: percent_of(1099, 10) = 110."""
    if cents < 0 or not 0 <= percent <= 100:
        raise ValueError("cents must not be negative and percent must be between 0 and 100")
    return (cents * percent + 50) // 100


class BulkDiscount:
    """`percent`% off every line where at least `min_qty` of the same product are bought."""

    def __init__(self, min_qty, percent):
        self.min_qty, self.percent = min_qty, percent
        self.name = f"bulk {percent}% on {min_qty}+"

    def amount(self, lines, customer, subtotal_cents):
        return sum(percent_of(line.total_cents, self.percent) for line in lines if line.qty >= self.min_qty)


class TierDiscount:
    """A percentage of the whole subtotal that depends on the customer's tier."""

    def __init__(self, percent_by_tier):
        self.percent_by_tier = dict(percent_by_tier)
        self.name = "loyalty"

    def amount(self, lines, customer, subtotal_cents):
        return percent_of(subtotal_cents, self.percent_by_tier.get(customer.tier, 0))


class CouponOff:
    """A fixed amount off, only when the subtotal reaches `min_spend_cents`."""

    def __init__(self, code, cents, min_spend_cents=0):
        self.code, self.cents, self.min_spend_cents = code, cents, min_spend_cents
        self.name = f"coupon {code}"

    def amount(self, lines, customer, subtotal_cents):
        return self.cents if subtotal_cents >= self.min_spend_cents else 0


class FlatShipping:
    def __init__(self, cents):
        self.cents = cents

    def cost(self, amount_cents):
        return self.cents


class FreeShippingOver:
    """Shipping is free when the goods (after discounts) cost at least `threshold_cents`."""

    def __init__(self, threshold_cents, otherwise_cents):
        self.threshold_cents, self.otherwise_cents = threshold_cents, otherwise_cents

    def cost(self, amount_cents):
        return 0 if amount_cents >= self.threshold_cents else self.otherwise_cents


def price_order(lines, customer, discounts=(), shipping=None):
    """Combine the strategies into a Quote.

    Every discount looks at the ORIGINAL prices. Their sum is capped at the subtotal, so the goods never cost less than nothing.
    Shipping is decided on what is left to pay for the goods.
    """
    subtotal = sum(line.total_cents for line in lines)
    applied, remaining = [], subtotal
    for rule in discounts:
        cents = min(rule.amount(lines, customer, subtotal), remaining)
        if cents > 0:
            applied.append((rule.name, cents))
            remaining -= cents
    delivery = shipping.cost(remaining) if shipping is not None and lines else 0
    return Quote(subtotal, tuple(applied), delivery, remaining + delivery)
