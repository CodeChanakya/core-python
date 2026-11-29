import unittest

from bill import energy_charge, rupees, slab_of, tax, total_bill


class EnergyChargeTest(unittest.TestCase):
    def test_zero_units(self):
        self.assertEqual(energy_charge(0), 0)

    def test_inside_the_first_slab(self):
        self.assertEqual(energy_charge(80), 80 * 450)

    def test_exactly_the_end_of_the_first_slab(self):
        self.assertEqual(energy_charge(100), 45_000)

    def test_one_unit_into_the_second_slab(self):
        self.assertEqual(energy_charge(101), 45_000 + 650)

    def test_middle_of_the_third_slab(self):
        # 100 at 4.50, 100 at 6.50, 50 at 8.50
        self.assertEqual(energy_charge(250), 45_000 + 65_000 + 50 * 850)

    def test_exactly_the_end_of_the_third_slab(self):
        self.assertEqual(energy_charge(400), 45_000 + 65_000 + 170_000)

    def test_the_open_ended_last_slab(self):
        self.assertEqual(energy_charge(520), 280_000 + 120 * 1000)

    def test_never_negative(self):
        self.assertEqual(energy_charge(-5), 0)

    def test_cost_never_goes_down_as_units_go_up(self):
        charges = [energy_charge(units) for units in range(0, 600, 7)]
        self.assertEqual(charges, sorted(charges))


class TaxTest(unittest.TestCase):
    def test_five_percent(self):
        self.assertEqual(tax(100_000), 5_000)

    def test_half_a_paisa_rounds_up(self):
        self.assertEqual(tax(10), 1)    # 0.5 -> 1

    def test_under_half_a_paisa_rounds_down(self):
        self.assertEqual(tax(9), 0)     # 0.45 -> 0

    def test_no_charge_no_tax(self):
        self.assertEqual(tax(0), 0)


class TotalBillTest(unittest.TestCase):
    def test_no_use_still_pays_the_fixed_charge(self):
        self.assertEqual(total_bill(0), 5_000)

    def test_worked_example(self):
        # 250 units: energy 152,500; tax 7,625; fixed 5,000
        self.assertEqual(total_bill(250), 152_500 + 7_625 + 5_000)


class SlabOfTest(unittest.TestCase):
    def test_slab_numbers_on_each_edge(self):
        cases = {0: 0, 1: 1, 100: 1, 101: 2, 200: 2, 201: 3, 400: 3, 401: 4, 1000: 4}
        for units, slab in cases.items():
            self.assertEqual(slab_of(units), slab, units)


class RupeesTest(unittest.TestCase):
    def test_formats(self):
        self.assertEqual(rupees(5), "0.05")
        self.assertEqual(rupees(123_456), "1,234.56")


if __name__ == "__main__":
    unittest.main()
