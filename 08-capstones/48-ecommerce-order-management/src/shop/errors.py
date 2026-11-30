class ShopError(Exception):
    """Base class of every error the shop raises on purpose."""


class UnknownProduct(ShopError):
    def __init__(self, sku):
        super().__init__(f"no product with sku {sku!r}")
        self.sku = sku


class InsufficientStock(ShopError):
    def __init__(self, sku, available, wanted):
        super().__init__(f"{sku}: {available} in stock, {wanted} wanted")
        self.sku, self.available, self.wanted = sku, available, wanted


class InvalidQuantity(ShopError):
    """A quantity that is not a whole number of at least 1."""


class EmptyOrder(ShopError):
    """An order with no items."""


class InvalidTransition(ShopError):
    def __init__(self, order_id, old, new):
        super().__init__(f"order {order_id} cannot go from {old.value} to {new.value}")
        self.order_id, self.old, self.new = order_id, old, new


class PaymentMismatch(ShopError):
    def __init__(self, order_id, expected, paid):
        super().__init__(f"order {order_id} costs {expected} cents, {paid} paid")
        self.order_id, self.expected, self.paid = order_id, expected, paid


class OrderNotFound(ShopError):
    def __init__(self, order_id):
        super().__init__(f"no order {order_id!r}")
        self.order_id = order_id
