"""Functions that work for any type, and still keep the type."""
from collections.abc import Callable, Hashable, Iterable, Sequence
from typing import Protocol

from .types import Cents


def first[T](items: Sequence[T]) -> T | None:
    """The first item, or None. For a list of str the answer is `str | None`; for ints, `int | None`."""
    return items[0] if items else None


def group_by[T, K: Hashable](items: Iterable[T], key: Callable[[T], K]) -> dict[K, list[T]]:
    """Group items by a key. K must be usable as a dictionary key (Hashable)."""
    groups: dict[K, list[T]] = {}
    for item in items:
        groups.setdefault(key(item), []).append(item)
    return groups


class HasAmount(Protocol):
    """Anything with a read-only `amount` in cents. It does not have to inherit from this class."""

    @property
    def amount(self) -> Cents: ...


def total_amount(items: Iterable[HasAmount]) -> Cents:
    return Cents(sum(item.amount for item in items))
