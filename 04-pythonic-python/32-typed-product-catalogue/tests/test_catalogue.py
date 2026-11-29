import unittest
from dataclasses import FrozenInstanceError

from catalogue import Catalogue, Category, Product, from_row, to_dict


def make(name="Item", cents=1000, category=Category.BOOKS, **extra):
    return Product(cents, name, category, **extra)


class CategoryTest(unittest.TestCase):
    def test_parse_ignores_case_and_spaces(self):
        self.assertIs(Category.parse("  BoOkS "), Category.BOOKS)

    def test_parse_rejects_unknown(self):
        with self.assertRaisesRegex(ValueError, "choose from"):
            Category.parse("gadgets")

    def test_members_are_unique_objects(self):
        self.assertIs(Category("toys"), Category.TOYS)
        self.assertEqual(len(Category), 4)


class ProductTest(unittest.TestCase):
    def test_price_formatting(self):
        self.assertEqual(make(cents=2999).price, "$29.99")
        self.assertEqual(make(cents=5).price, "$0.05")
        self.assertEqual(make(cents=1200).price, "$12.00")

    def test_validation(self):
        with self.assertRaises(ValueError):
            make(cents=-1)
        with self.assertRaises(ValueError):
            make(name="   ")
        with self.assertRaises(TypeError):
            make(cents="10")
        with self.assertRaises(TypeError):
            make(cents=True)

    def test_zero_price_is_allowed(self):
        self.assertEqual(make(cents=0).price, "$0.00")

    def test_frozen(self):
        with self.assertRaises(FrozenInstanceError):
            make().price_cents = 5

    def test_equality_ignores_nothing_but_sorting_uses_price_then_name(self):
        a, b = make("A", 500), make("B", 500)
        c = make("C", 100)
        self.assertEqual(sorted([a, b, c]), [c, a, b])

    def test_same_values_are_equal(self):
        self.assertEqual(make("A", 500), make("A", 500))

    def test_discount_makes_a_new_product(self):
        original = make(cents=1000)
        cheaper = original.discounted(25)
        self.assertEqual(cheaper.price_cents, 750)
        self.assertEqual(original.price_cents, 1000)
        self.assertIsNot(original, cheaper)

    def test_discount_limits(self):
        self.assertEqual(make(cents=1000).discounted(0).price_cents, 1000)
        self.assertEqual(make(cents=1000).discounted(100).price_cents, 0)
        for bad in (-1, 101):
            with self.assertRaises(ValueError):
                make().discounted(bad)

    def test_defaults(self):
        product = make()
        self.assertEqual(product.tags, ())
        self.assertIsNone(product.sku)

    def test_describe(self):
        self.assertEqual(make("Pen", 150, Category.TOOLS).describe(), "Pen (tools) $1.50")


class CatalogueTest(unittest.TestCase):
    def setUp(self):
        self.shop = Catalogue()
        for product in (make("Novel", 1500), make("Atlas", 3000), make("Ball", 700, Category.TOYS, tags=("round",))):
            self.shop.add(product)

    def test_duplicate_name_rejected(self):
        with self.assertRaises(ValueError):
            self.shop.add(make("Novel", 1))

    def test_by_category_sorted_by_price(self):
        self.assertEqual([p.name for p in self.shop.by_category(Category.BOOKS)], ["Novel", "Atlas"])

    def test_cheaper_than_is_strict(self):
        self.assertEqual([p.name for p in self.shop.cheaper_than(1500)], ["Ball"])
        self.assertEqual(self.shop.cheaper_than(0), [])

    def test_find(self):
        self.assertEqual(self.shop.find("Atlas").price_cents, 3000)
        self.assertIsNone(self.shop.find("Nope"))

    def test_total_and_counts(self):
        self.assertEqual(self.shop.total_value_cents(), 5200)
        self.assertEqual(self.shop.count_by_category(), {Category.BOOKS: 2, Category.TOYS: 1})

    def test_tags(self):
        self.assertEqual([p.name for p in self.shop.with_tag("round")], ["Ball"])

    def test_two_catalogues_do_not_share_a_list(self):
        self.assertIsNot(Catalogue().products, Catalogue().products)
        other = Catalogue()
        other.add(make("Solo"))
        self.assertEqual(len(Catalogue().products), 0)


class ConversionTest(unittest.TestCase):
    def test_from_row(self):
        product = from_row({"name": "X", "price": "9.99", "category": "FOOD", "tags": "a;b;", "sku": ""})
        self.assertEqual(product.price_cents, 999)
        self.assertEqual(product.tags, ("a", "b"))
        self.assertIsNone(product.sku)
        self.assertIs(product.category, Category.FOOD)

    def test_from_row_rounds_instead_of_cutting(self):
        self.assertEqual(from_row({"name": "X", "price": "19.99", "category": "food"}).price_cents, 1999)

    def test_to_dict(self):
        data = to_dict(make("Pen", 150, Category.TOOLS, tags=("a",), sku="T-1"))
        self.assertEqual(data["category"], "tools")
        self.assertEqual(data["price_cents"], 150)
        self.assertEqual(data["sku"], "T-1")


if __name__ == "__main__":
    unittest.main()
