import pytest

from shop import InsufficientStock, InvalidQuantity, Product, UnknownProduct


def test_available_and_unknown(catalog):
    assert catalog.available("KB-1") == 10
    with pytest.raises(UnknownProduct, match="NOPE"):
        catalog.available("NOPE")
    with pytest.raises(UnknownProduct):
        catalog.product("NOPE")


def test_reserve_takes_stock(catalog):
    catalog.reserve({"KB-1": 3, "MS-2": 5})
    assert (catalog.available("KB-1"), catalog.available("MS-2")) == (7, 0)


def test_reserving_exactly_what_is_left_works_and_one_more_fails(catalog):
    catalog.reserve({"MS-2": 5})
    with pytest.raises(InsufficientStock) as caught:
        catalog.reserve({"MS-2": 1})
    assert (caught.value.available, caught.value.wanted) == (0, 1)


def test_reserve_is_all_or_nothing(catalog):
    with pytest.raises(InsufficientStock, match="MS-2"):
        catalog.reserve({"KB-1": 2, "CB-3": 4, "MS-2": 6})
    assert (catalog.available("KB-1"), catalog.available("CB-3"), catalog.available("MS-2")) == (10, 100, 5)


def test_reserve_with_an_unknown_item_takes_nothing(catalog):
    with pytest.raises(UnknownProduct):
        catalog.reserve({"KB-1": 2, "NOPE": 1})
    assert catalog.available("KB-1") == 10


@pytest.mark.parametrize("qty", [0, -1, 1.5, "2", None, True])
def test_bad_quantities(catalog, qty):
    with pytest.raises(InvalidQuantity):
        catalog.reserve({"KB-1": qty})
    with pytest.raises(InvalidQuantity):
        catalog.restock("KB-1", qty)
    assert catalog.available("KB-1") == 10


def test_release_and_restock(catalog):
    catalog.reserve({"KB-1": 4})
    catalog.release({"KB-1": 4})
    catalog.restock("KB-1", 5)
    assert catalog.available("KB-1") == 15


def test_set_price_replaces_the_product_but_not_the_stock(catalog):
    catalog.set_price("KB-1", 4_000)
    assert catalog.product("KB-1") == Product("KB-1", "Keyboard", 4_000)
    assert catalog.available("KB-1") == 10


def test_negative_starting_stock_is_refused(catalog):
    with pytest.raises(ValueError):
        catalog.add(Product("X", "Thing", 5), -1)
