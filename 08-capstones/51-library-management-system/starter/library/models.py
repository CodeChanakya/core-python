"""The plain data the library keeps. Nothing here has any rules in it."""
from dataclasses import dataclass
from datetime import date


@dataclass
class Book:
    isbn: str
    title: str
    author: str
    copies: int


@dataclass
class Member:
    id: int
    name: str
    fines_cents: int = 0


@dataclass(frozen=True)
class Loan:
    member_id: int
    isbn: str
    borrowed: date
    due: date
    renewals: int = 0
