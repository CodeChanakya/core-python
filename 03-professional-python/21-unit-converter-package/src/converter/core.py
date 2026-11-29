"""Finds the right module for a conversion."""
from . import length, mass, temperature
from .errors import UnitError

# Each group: (module, function that converts inside that module)
UNIT_GROUPS = {
    length.NAME: (length.UNITS, length.convert_length),
    mass.NAME: (mass.UNITS, mass.convert_mass),
    temperature.NAME: (temperature.UNITS, temperature.convert_temperature),
}


def group_of(unit):
    """The name of the group a unit belongs to, or UnitError."""
    for name, (units, _) in UNIT_GROUPS.items():
        if unit in units:
            return name
    raise UnitError(f"unknown unit: {unit!r}")


def convert(value, source, target):
    """Convert `value` from `source` units to `target` units, rounded to 6 decimal places.
    Unit names are not case sensitive, except that 'mm' and 'cm' are written in lower case."""
    source, target = source.lower(), target.lower()
    source_group, target_group = group_of(source), group_of(target)
    if source_group != target_group:
        raise UnitError(f"cannot convert {source_group} to {target_group}")
    function = UNIT_GROUPS[source_group][1]
    return round(function(value, source, target), 6)
