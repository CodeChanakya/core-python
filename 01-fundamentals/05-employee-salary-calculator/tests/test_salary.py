import unittest

import salary
from salary import gross_pay, hra, net_pay, provident_fund, tax


class AllowanceTest(unittest.TestCase):
    def test_hra_is_forty_percent_of_basic(self):
        self.assertEqual(hra(50_000), 20_000)

    def test_hra_rounds_down_to_a_whole_rupee(self):
        self.assertEqual(hra(10_001), 4_000)

    def test_provident_fund_is_twelve_percent_of_basic(self):
        self.assertEqual(provident_fund(50_000), 6_000)

    def test_zero_basic_gives_zero_everything(self):
        self.assertEqual((hra(0), provident_fund(0), gross_pay(0), net_pay(0)), (0, 0, 0, 0))


class GrossPayTest(unittest.TestCase):
    def test_basic_plus_hra(self):
        self.assertEqual(gross_pay(50_000), 70_000)

    def test_bonus_is_added(self):
        self.assertEqual(gross_pay(50_000, 5_000), 75_000)

    def test_bonus_defaults_to_zero(self):
        self.assertEqual(gross_pay(10_000), gross_pay(10_000, 0))


class TaxTest(unittest.TestCase):
    def test_no_tax_at_the_limit(self):
        self.assertEqual(tax(50_000), 0)

    def test_no_tax_below_the_limit(self):
        self.assertEqual(tax(10_000), 0)

    def test_tax_only_on_the_part_above_the_limit(self):
        self.assertEqual(tax(75_000), 2_500)

    def test_one_rupee_over_the_limit_rounds_down_to_no_tax(self):
        self.assertEqual(tax(50_001), 0)


class NetPayTest(unittest.TestCase):
    def test_worked_example(self):
        # gross 75,000; PF 6,000; tax 2,500; net 66,500
        self.assertEqual(net_pay(50_000, 5_000), 66_500)

    def test_low_salary_pays_no_tax(self):
        # basic 20,000; HRA 8,000; gross 28,000; PF 2,400; net 25,600
        self.assertEqual(net_pay(20_000), 25_600)


class ConstantsTest(unittest.TestCase):
    def test_constants_are_named_in_capitals(self):
        names = [name for name in dir(salary) if name.endswith("_PERCENT") or name.endswith("_LIMIT")]
        self.assertEqual(sorted(names), ["HRA_PERCENT", "PF_PERCENT", "TAX_FREE_LIMIT", "TAX_PERCENT"])
        for name in names:
            self.assertEqual(name, name.upper())


if __name__ == "__main__":
    unittest.main()
