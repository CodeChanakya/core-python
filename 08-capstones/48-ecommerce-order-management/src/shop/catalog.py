"""What the shop sells, and how many of each it has."""
from .errors import InsufficientStock, InvalidQuantity, UnknownProduct


def check_qty(qty):
    if isinstance(qty, bool) or not isinstance(qty, int) or qty < 1:
        raise InvalidQuantity(f"quantity must be a whole number of at least 1, not {qty!r}")
    return qty


class Catalog:
    def __init__(self):
        self._products = {}
        self._stock = {}

    def add(self, product, stock=0):
        if stock < 0:
            raise ValueError("stock cannot be negative")
        self._products[product.sku] = product
        self._stock[product.sku] = stock

    def product(self, sku):
        try:
            return self._products[sku]
        except KeyError:
            raise UnknownProduct(sku) from None

    def available(self, sku):
        self.product(sku)
        return self._stock[sku]

    def set_price(self, sku, price_cents):
        old = self.product(sku)
        self._products[sku] = type(old)(old.sku, old.name, price_cents)

    def restock(self, sku, qty):
        check_qty(qty)
        self._stock[self.product(sku).sku] += qty

    def reserve(self, wanted):
        """Take `wanted` ({sku: qty}) out of stock, ALL or NOTHING: if one item is short, none are taken."""
        for sku, qty in wanted.items():
            check_qty(qty)
            if qty > self.available(sku):
                raise InsufficientStock(sku, self._stock[sku], qty)
        for sku, qty in wanted.items():
            self._stock[sku] -= qty

    def release(self, wanted):
        """Put reserved items back."""
        for sku, qty in wanted.items():
            self._stock[sku] += qty
