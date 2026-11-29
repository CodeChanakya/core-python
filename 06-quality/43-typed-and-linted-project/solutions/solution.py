"""Worked answers to exercises 2, 3 and 5. They pass `mypy --strict` (the tests check that)."""
from collections.abc import Hashable, Iterable, Sequence
from typing import Literal, TypedDict


def average(values: Sequence[float]) -> float | None:
    """Exercise 2: the average, or None when there is nothing to average."""
    if not values:
        return None
    return sum(values) / len(values)


def percent_change(old: float, new: float) -> float | None:
    """Exercise 2: how much `new` differs from `old`, in percent. None when `old` is zero."""
    if old == 0:
        return None
    return (new - old) / old * 100


def chunks[T](items: Sequence[T], size: int) -> list[list[T]]:
    """Exercise 3: split into lists of at most `size`. chunks([1,2,3,4,5], 2) -> [[1,2],[3,4],[5]]."""
    if size < 1:
        raise ValueError("size must be at least 1")
    return [list(items[start:start + size]) for start in range(0, len(items), size)]


def unique[T: Hashable](items: Iterable[T]) -> list[T]:
    """Exercise 3: remove duplicates and keep the first of each, in order."""
    seen: set[T] = set()
    result: list[T] = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


Kind = Literal["income", "expense"]


class Row(TypedDict):
    kind: Kind
    memo: str
    cents: int


def parse_row(raw: dict[str, str]) -> Row:
    """Exercise 5: check a dictionary of text and return a typed Row. Raises ValueError with a clear message."""
    for key in ("kind", "memo", "cents"):
        if key not in raw:
            raise ValueError(f"missing {key!r}")
    kind = raw["kind"]
    if kind == "income":
        checked: Kind = "income"
    elif kind == "expense":
        checked = "expense"
    else:
        raise ValueError(f"kind must be 'income' or 'expense', not {kind!r}")
    try:
        cents = int(raw["cents"])
    except ValueError:
        raise ValueError(f"cents must be a whole number, not {raw['cents']!r}") from None
    return {"kind": checked, "memo": raw["memo"], "cents": cents}
