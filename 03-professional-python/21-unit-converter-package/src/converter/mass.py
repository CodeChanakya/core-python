"""Mass. Every unit is stored as how many kilograms it is."""
from .errors import UnitError

NAME = "mass"
UNITS = {
    "g": 0.001,
    "kg": 1.0,
    "tonne": 1000.0,
    "oz": 0.028349523125,
    "lb": 0.45359237,
}


def convert_mass(value, source, target):
    """Convert by going through kilograms."""
    for unit in (source, target):
        if unit not in UNITS:
            raise UnitError(f"unknown mass unit: {unit!r}")
    kilograms = value * UNITS[source]
    return kilograms / UNITS[target]
