"""Errors that belong to this package."""


class UnitError(ValueError):
    """Raised for an unknown unit or a conversion that makes no sense, such as metres to kilograms."""
