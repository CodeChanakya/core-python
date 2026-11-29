"""Six type mistakes. mypy finds every one without running anything."""
from datetime import date


def total_cents(amounts: list[int]) -> int:
    return sum(amounts)


def label(count: int) -> str:
    return count


def find_owner(owners: dict[str, str], name: str) -> str | None:
    return owners.get(name)


def shout(owners: dict[str, str]) -> str:
    owner = find_owner(owners, "ana")
    return owner.upper()


names = ["1", "2"]
total_cents(names)
days: int = date(2026, 6, 15)
label(1).append("x")
total_cents()
