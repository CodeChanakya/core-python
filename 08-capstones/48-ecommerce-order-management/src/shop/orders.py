"""The OrderService: it places orders and moves them through their life cycle."""
from .catalog import check_qty
from .errors import EmptyOrder, InvalidTransition, OrderNotFound, PaymentMismatch
from .models import ALLOWED, Event, Line, Order, Status
from .pricing import price_order

_REVENUE = {Status.PAID, Status.SHIPPED, Status.DELIVERED}


class OrderService:
    def __init__(self, catalog, discounts=(), shipping=None, listeners=()):
        self.catalog = catalog
        self.discounts = tuple(discounts)
        self.shipping = shipping
        self.listeners = list(listeners)
        self.listener_errors = []                 # a broken listener must not undo an order, so its errors are kept here
        self._orders = {}
        self._counter = 0

    # ---- helpers ---------------------------------------------------------------------------------
    def _emit(self, order, old):
        event = Event(order.id, old, order.status)
        for listener in self.listeners:
            try:
                listener(event)
            except Exception as error:                    # noqa: BLE001  (the whole point is to keep going)
                self.listener_errors.append((event, error))

    def _move(self, order_id, new):
        order = self.get(order_id)
        if new not in ALLOWED[order.status]:
            raise InvalidTransition(order.id, order.status, new)
        old, order.status = order.status, new
        order.history.append(new)
        self._emit(order, old)
        return order

    @staticmethod
    def _wanted(order):
        return {line.sku: line.qty for line in order.lines}

    # ---- the life cycle --------------------------------------------------------------------------
    def place_order(self, customer, items):
        """`items` is a list of (sku, qty). Repeated skus are merged. Stock is reserved, prices are copied into the order."""
        wanted = {}
        for sku, qty in items:
            wanted[sku] = wanted.get(sku, 0) + check_qty(qty)
        if not wanted:
            raise EmptyOrder("an order needs at least one item")
        lines = []
        for sku, qty in wanted.items():
            product = self.catalog.product(sku)
            lines.append(Line(product.sku, product.name, product.price_cents, qty))
        self.catalog.reserve(wanted)                   # may raise InsufficientStock: then nothing was taken
        self._counter += 1
        order = Order(f"ORD-{self._counter:04d}", customer, tuple(lines), price_order(lines, customer, self.discounts, self.shipping))
        self._orders[order.id] = order
        self._emit(order, None)
        return order

    def pay(self, order_id, paid_cents):
        order = self.get(order_id)
        if order.status is Status.NEW and paid_cents != order.quote.total_cents:
            raise PaymentMismatch(order.id, order.quote.total_cents, paid_cents)
        return self._move(order_id, Status.PAID)

    def ship(self, order_id):
        return self._move(order_id, Status.SHIPPED)

    def deliver(self, order_id):
        return self._move(order_id, Status.DELIVERED)

    def cancel(self, order_id):
        """Cancel an order that has not shipped. The stock goes back. Returns the cents to refund (0 if it was never paid)."""
        order = self.get(order_id)
        was_paid = order.status is Status.PAID
        self._move(order_id, Status.CANCELLED)
        self.catalog.release(self._wanted(order))
        return order.quote.total_cents if was_paid else 0

    # ---- looking ---------------------------------------------------------------------------------
    def get(self, order_id):
        try:
            return self._orders[order_id]
        except KeyError:
            raise OrderNotFound(order_id) from None

    def orders_for(self, customer_name):
        return [order for order in self._orders.values() if order.customer.name == customer_name]

    def in_status(self, status):
        return [order for order in self._orders.values() if order.status is status]

    def revenue_cents(self):
        """Money kept: orders that are paid, shipped or delivered."""
        return sum(order.quote.total_cents for order in self._orders.values() if order.status in _REVENUE)
