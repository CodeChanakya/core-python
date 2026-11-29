import unittest

import converter
from converter import UnitError, cli, convert
from converter import length, mass, temperature


class LengthTest(unittest.TestCase):
    def test_km_to_m(self):
        self.assertEqual(convert(1, "km", "m"), 1000)

    def test_mile_to_km(self):
        self.assertEqual(convert(1, "mile", "km"), 1.609344)

    def test_inch_to_cm(self):
        self.assertEqual(convert(1, "inch", "cm"), 2.54)

    def test_same_unit_changes_nothing(self):
        self.assertEqual(convert(7, "m", "m"), 7)

    def test_there_and_back(self):
        self.assertAlmostEqual(convert(convert(12.5, "ft", "m"), "m", "ft"), 12.5, places=5)

    def test_zero(self):
        self.assertEqual(convert(0, "km", "mile"), 0)

    def test_unit_names_ignore_case(self):
        self.assertEqual(convert(1, "KM", "M"), 1000)


class MassTest(unittest.TestCase):
    def test_kg_to_g(self):
        self.assertEqual(convert(1, "kg", "g"), 1000)

    def test_lb_to_kg(self):
        self.assertEqual(convert(1, "lb", "kg"), 0.453592)

    def test_tonne(self):
        self.assertEqual(convert(2, "tonne", "kg"), 2000)


class TemperatureTest(unittest.TestCase):
    def test_boiling_point(self):
        self.assertEqual(convert(100, "c", "f"), 212)

    def test_freezing_point(self):
        self.assertEqual(convert(0, "c", "f"), 32)

    def test_both_scales_agree_at_minus_40(self):
        self.assertEqual(convert(-40, "c", "f"), -40)

    def test_kelvin(self):
        self.assertEqual(convert(0, "c", "k"), 273.15)
        self.assertEqual(convert(0, "k", "c"), -273.15)

    def test_below_absolute_zero(self):
        with self.assertRaises(ValueError):
            convert(-300, "c", "f")

    def test_absolute_zero_itself_is_allowed(self):
        self.assertEqual(convert(0, "k", "f"), -459.67)


class ErrorTest(unittest.TestCase):
    def test_mixing_groups(self):
        with self.assertRaisesRegex(UnitError, "cannot convert length to mass"):
            convert(1, "m", "kg")

    def test_unknown_unit(self):
        with self.assertRaises(UnitError):
            convert(1, "parsec", "m")

    def test_unit_error_is_a_value_error(self):
        self.assertTrue(issubclass(UnitError, ValueError))

    def test_module_level_unknown_unit(self):
        with self.assertRaises(UnitError):
            length.convert_length(1, "m", "kg")


class PackageTest(unittest.TestCase):
    def test_public_names(self):
        self.assertEqual(sorted(converter.__all__), sorted(["convert", "UnitError", "UNIT_GROUPS", "__version__"]))

    def test_module_names_include_the_package(self):
        self.assertEqual(converter.length.__name__, "converter.length")

    def test_every_group_has_a_name_and_units(self):
        for module in (length, mass, temperature):
            self.assertIn(module.NAME, converter.UNIT_GROUPS)
            self.assertTrue(module.UNITS)


class CommandLineTest(unittest.TestCase):
    def test_a_good_line(self):
        self.assertEqual(cli.run(["5", "km", "m"]), "5 km = 5000 m")

    def test_wrong_number_of_arguments(self):
        self.assertTrue(cli.run(["1", "m"]).startswith("usage:"))
        self.assertTrue(cli.run([]).startswith("usage:"))

    def test_not_a_number(self):
        self.assertEqual(cli.run(["abc", "km", "m"]), "error: 'abc' is not a number")

    def test_unit_error_becomes_text(self):
        self.assertEqual(cli.run(["1", "m", "kg"]), "error: cannot convert length to mass")

    def test_list_units(self):
        lines = cli.list_units()
        self.assertEqual(len(lines), 3)
        self.assertTrue(lines[0].startswith("length: "))


if __name__ == "__main__":
    unittest.main()
