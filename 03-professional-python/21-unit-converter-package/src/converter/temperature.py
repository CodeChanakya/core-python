"""Temperature. Units are not simple multiples of each other, so each one needs its own formula."""
from .errors import UnitError

NAME = "temperature"
UNITS = {"c": None, "f": None, "k": None}        # the keys are what matters here

ABSOLUTE_ZERO_C = -273.15


def _to_celsius(value, unit):
    if unit == "c":
        return value
    if unit == "f":
        return (value - 32) * 5 / 9
    return value - 273.15                         # kelvin


def _from_celsius(celsius, unit):
    if unit == "c":
        return celsius
    if unit == "f":
        return celsius * 9 / 5 + 32
    return celsius + 273.15


def convert_temperature(value, source, target):
    """Convert by going through Celsius. Refuses temperatures below absolute zero."""
    for unit in (source, target):
        if unit not in UNITS:
            raise UnitError(f"unknown temperature unit: {unit!r}")
    celsius = _to_celsius(value, source)
    if celsius < ABSOLUTE_ZERO_C - 1e-9:
        raise ValueError("that is colder than absolute zero")
    return _from_celsius(celsius, target)
