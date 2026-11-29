"""Names that mean more than `str` and `int`."""
from typing import Literal, NewType, TypedDict

AccountName = NewType("AccountName", str)      # still a str at run time, but mypy will not let you pass any str
Cents = NewType("Cents", int)                  # money is whole cents, never a float

Style = Literal["plain", "accounting"]         # only these two exact strings are accepted


class Row(TypedDict):
    """One line of input before it is checked: a dict that has exactly these keys."""

    day: str
    memo: str
    amount: str
    source: str
    target: str
