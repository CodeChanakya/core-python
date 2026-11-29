import unittest

import tax


class SlabTaxTest(unittest.TestCase):
    def test_inside_the_first_slab_is_free(self):
        self.assertEqual(tax.slab_tax(250_000), 0)

    def test_exactly_on_a_limit(self):
        self.assertEqual(tax.slab_tax(300_000), 0)
        self.assertEqual(tax.slab_tax(700_000), 20_000)

    def test_each_slab_is_taxed_at_its_own_rate(self):
        # By hand for 800,000: 300,000 at 0%, 400,000 at 5%, 100,000 at 10%
        # = 0 + 20,000 + 10,000
        self.assertEqual(tax.slab_tax(800_000), 30_000)

    def test_top_slab(self):
        # By hand: 0 + 400,000 x 5% + 300,000 x 10% + 200,000 x 20% = 20,000 + 30,000 + 40,000
        self.assertEqual(tax.slab_tax(1_200_000), 90_000)

    def test_zero_income(self):
        self.assertEqual(tax.slab_tax(0), 0)

    def test_negative_income_is_refused(self):
        with self.assertRaises(ValueError):
            tax.slab_tax(-1)

    def test_custom_slabs(self):
        self.assertEqual(tax.slab_tax(200, slabs=[(100, 0), (float("inf"), 50)]), 50)

    def test_more_income_never_means_less_tax(self):
        taxes = [tax.slab_tax(i) for i in range(0, 2_000_000, 50_000)]
        self.assertEqual(taxes, sorted(taxes))


class GstTest(unittest.TestCase):
    def test_default_rate(self):
        self.assertEqual(tax.gst_amount(1000), 180)

    def test_rate_by_position_and_by_name(self):
        self.assertEqual(tax.gst_amount(1000, 5), 50)
        self.assertEqual(tax.gst_amount(rate=12, price=1000), 120)

    def test_price_with_gst(self):
        self.assertEqual(tax.price_with_gst(1000), 1180)

    def test_split_is_the_reverse(self):
        self.assertEqual(tax.split_gst(1180), (1000.0, 180.0))

    def test_split_returns_a_tuple_of_two(self):
        self.assertEqual(len(tax.split_gst(236)), 2)

    def test_zero_rate(self):
        self.assertEqual(tax.split_gst(500, rate=0), (500.0, 0.0))


class ParametersTest(unittest.TestCase):
    def test_net_pay(self):
        # 900,000 - tax(900,000) = 900,000 - (20,000 + 20,000) = 860,000
        self.assertEqual(tax.net_pay(900_000), 860_000)

    def test_bonus_and_deductions_must_be_named(self):
        with self.assertRaises(TypeError):
            tax.net_pay(900_000, 50_000)

    def test_deductions_lower_the_taxable_amount(self):
        self.assertGreater(tax.net_pay(900_000, deductions=100_000), 760_000)

    def test_total_tax_takes_any_number_of_incomes(self):
        self.assertEqual(tax.total_tax(), 0)
        self.assertEqual(tax.total_tax(800_000), 30_000)
        self.assertEqual(tax.total_tax(800_000, 800_000), 60_000)

    def test_describe_sorts_the_details(self):
        self.assertEqual(tax.describe("Asha", city="Pune", age=34), "Asha: age=34, city=Pune")

    def test_describe_without_details(self):
        self.assertEqual(tax.describe("Dev"), "Dev: (no details)")

    def test_default_list_is_not_shared_between_calls(self):
        self.assertEqual(tax.add_to_bill("a"), ["a"])
        self.assertEqual(tax.add_to_bill("b"), ["b"])

    def test_a_list_you_pass_is_used(self):
        mine = ["x"]
        self.assertIs(tax.add_to_bill("y", mine), mine)
        self.assertEqual(mine, ["x", "y"])


class FactorialTest(unittest.TestCase):
    def test_small_values(self):
        self.assertEqual([tax.factorial(n) for n in range(6)], [1, 1, 2, 6, 24, 120])

    def test_negative_is_refused(self):
        with self.assertRaises(ValueError):
            tax.factorial(-1)


if __name__ == "__main__":
    unittest.main()
