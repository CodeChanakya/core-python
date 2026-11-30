import pytest

from shop import BulkDiscount, Catalog, CouponOff, Customer, FreeShippingOver, OrderService, Product, TierDiscount


@pytest.fixture
def catalog():
    shop_catalog = Catalog()
    for sku, name, price, stock in [("KB-1", "Keyboard", 5000, 10), ("MS-2", "Mouse", 2000, 5), ("CB-3", "Cable", 600, 100)]:
        shop_catalog.add(Product(sku, name, price), stock)
    return shop_catalog


@pytest.fixture
def events():
    return []


@pytest.fixture
def service(catalog, events):
    discounts = [BulkDiscount(10, 10), TierDiscount({"silver": 5, "gold": 10}), CouponOff("SAVE5", 500, 5000)]
    return OrderService(catalog, discounts, FreeShippingOver(7500, 500), listeners=[events.append])


@pytest.fixture
def asha():
    return Customer("Asha", "gold")


@pytest.fixture
def ravi():
    return Customer("Ravi")
