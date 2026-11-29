"""A shopping cart. Adding the same sku twice makes one line with the quantities added."""
from dataclasses import dataclass
from decimal import Decimal

from .money import to_money


class CartError(ValueError):
    """The cart was used in a way that does not make sense."""


@dataclass(frozen=True)
class Line:
    sku: str
    name: str
    unit_price: Decimal
    quantity: int

    @property
    def total(self):
        return to_money(self.unit_price * self.quantity)


class Cart:
    def __init__(self):
        self._lines = {}

    def add(self, sku, name, unit_price, quantity=1):
        price = to_money(unit_price)
        if price < 0:
            raise CartError("a price cannot be negative")
        if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity < 1:
            raise CartError("quantity must be a whole number of at least 1")
        old = self._lines.get(sku)
        if old is not None:
            if old.unit_price != price:
                raise CartError(f"{sku} is already in the cart at {old.unit_price}, not {price}")
            quantity += old.quantity
        self._lines[sku] = Line(sku, name, price, quantity)

    def remove(self, sku, quantity=None):
        """Remove a whole line, or `quantity` units of it."""
        if sku not in self._lines:
            raise CartError(f"{sku} is not in the cart")
        line = self._lines[sku]
        if quantity is None or quantity == line.quantity:
            del self._lines[sku]
        elif 0 < quantity < line.quantity:
            self._lines[sku] = Line(sku, line.name, line.unit_price, line.quantity - quantity)
        else:
            raise CartError(f"cannot remove {quantity} of {sku}: only {line.quantity} in the cart")

    @property
    def lines(self):
        return [self._lines[sku] for sku in sorted(self._lines)]

    @property
    def subtotal(self):
        return to_money(sum((line.total for line in self.lines), Decimal("0")))

    @property
    def is_empty(self):
        return not self._lines

    def __len__(self):
        """Number of units, not lines."""
        return sum(line.quantity for line in self._lines.values())
