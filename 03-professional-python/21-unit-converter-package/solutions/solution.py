"""Worked answers to exercises 3, 4 and 5. They use the converter package from ../src."""
from converter import UnitError, convert
from converter.core import group_of


def convert_all(value, source, targets):
    """Exercise 3: convert one value into many units, as {unit: result}."""
    return {target: convert(value, source, target) for target in targets}


def best_unit(value_in_metres):
    """Exercise 4: the largest length unit (from mm, m, km) for which the number is 1 or more."""
    for unit in ("km", "m", "cm", "mm"):
        converted = convert(value_in_metres, "m", unit)
        if converted >= 1:
            return unit, converted
    return "mm", convert(value_in_metres, "m", "mm")


def try_convert(value, source, target):
    """Exercise 5: the answer, or None when the conversion is not possible."""
    try:
        return convert(value, source, target)
    except (UnitError, ValueError):
        return None


def same_group(unit_a, unit_b):
    """Extra: True when two units can be converted into each other."""
    return group_of(unit_a.lower()) == group_of(unit_b.lower())
