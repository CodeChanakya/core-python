import dataclasses

import pytest

from shop import ALLOWED, Customer, Line, Product, Status


def test_a_product_is_frozen():
    product = Product("A-1", "Thing", 100)
    with pytest.raises(dataclasses.FrozenInstanceError):
        product.price_cents = 5


@pytest.mark.parametrize("sku, name, price", [("", "Thing", 100), ("A", " ", 100), ("A", "Thing", 0), ("A", "Thing", -5),
                                              ("A", "Thing", 9.99), ("A", "Thing", True)])
def test_a_bad_product_is_refused(sku, name, price):
    with pytest.raises(ValueError):
        Product(sku, name, price)


@pytest.mark.parametrize("tier", ["standard", "silver", "gold"])
def test_good_tiers(tier):
    assert Customer("Asha", tier).tier == tier


@pytest.mark.parametrize("name, tier", [("", "gold"), ("  ", "standard"), ("Asha", "platinum")])
def test_a_bad_customer_is_refused(name, tier):
    with pytest.raises(ValueError):
        Customer(name, tier)


def test_a_customer_is_standard_by_default_and_equal_by_value():
    assert Customer("Asha").tier == "standard"
    assert Customer("Asha", "gold") == Customer("Asha", "gold")
    assert Customer("Asha", "gold") != Customer("Asha")


def test_a_line_knows_its_total():
    assert Line("A", "Thing", 250, 4).total_cents == 1000


def test_every_status_has_a_row_in_the_table():
    assert set(ALLOWED) == set(Status)


def test_nothing_can_leave_a_final_status():
    assert ALLOWED[Status.DELIVERED] == ALLOWED[Status.CANCELLED] == frozenset()


def test_no_status_leads_back_to_new():
    assert all(Status.NEW not in targets for targets in ALLOWED.values())
