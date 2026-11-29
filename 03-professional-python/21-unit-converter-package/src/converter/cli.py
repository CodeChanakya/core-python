"""A command-line front end. run() returns text instead of printing, so tests can read it."""
from .core import UNIT_GROUPS, convert
from .errors import UnitError

USAGE = "usage: python -m converter VALUE FROM TO     (for example: 5 km mile)"


def run(arguments):
    """Takes a list like ['5', 'km', 'mile'] and returns one line of text."""
    if len(arguments) != 3:
        return USAGE
    text, source, target = arguments
    try:
        value = float(text)
    except ValueError:
        return f"error: {text!r} is not a number"
    try:
        result = convert(value, source, target)
    except (UnitError, ValueError) as error:
        return f"error: {error}"
    return f"{value:g} {source} = {result:g} {target}"


def list_units():
    """Lines describing every group and its units."""
    return [f"{name}: {', '.join(sorted(units))}" for name, (units, _) in sorted(UNIT_GROUPS.items())]
