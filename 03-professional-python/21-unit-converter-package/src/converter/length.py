"""Length. Every unit is stored as how many metres it is."""
from .errors import UnitError

NAME = "length"
UNITS = {
    "mm": 0.001,
    "cm": 0.01,
    "m": 1.0,
    "km": 1000.0,
    "inch": 0.0254,
    "ft": 0.3048,
    "mile": 1609.344,
}


def convert_length(value, source, target):
    """Convert by going through metres: source -> metres -> target."""
    for unit in (source, target):
        if unit not in UNITS:
            raise UnitError(f"unknown length unit: {unit!r}")
    metres = value * UNITS[source]
    return metres / UNITS[target]
