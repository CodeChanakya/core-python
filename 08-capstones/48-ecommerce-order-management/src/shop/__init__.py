"""shop: a catalog with stock, pricing strategies and an order life cycle."""
from .catalog import Catalog
from .errors import (EmptyOrder, InsufficientStock, InvalidQuantity, InvalidTransition, OrderNotFound,
                     PaymentMismatch, ShopError, UnknownProduct)
from .models import ALLOWED, Customer, Event, Line, Order, Product, Quote, Status
from .orders import OrderService
from .pricing import (BulkDiscount, CouponOff, FlatShipping, FreeShippingOver, TierDiscount, percent_of,
                      price_order)

__all__ = ["Catalog", "OrderService", "Product", "Customer", "Line", "Order", "Quote", "Event", "Status", "ALLOWED",
           "BulkDiscount", "CouponOff", "TierDiscount", "FlatShipping", "FreeShippingOver", "percent_of", "price_order",
           "ShopError", "UnknownProduct", "InsufficientStock", "InvalidQuantity", "EmptyOrder", "InvalidTransition",
           "PaymentMismatch", "OrderNotFound"]
