"""converter: a small unit-conversion package.

This file runs the first time anything in the package is imported. It decides what
`from converter import ...` gives you.
"""
from .core import UNIT_GROUPS, convert
from .errors import UnitError

__version__ = "1.0"
__all__ = ["convert", "UnitError", "UNIT_GROUPS", "__version__"]   # what `from converter import *` exposes
