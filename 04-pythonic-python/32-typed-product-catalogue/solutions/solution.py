"""Worked answers to exercises 2, 3 and 5."""
from dataclasses import dataclass, field
from enum import Enum


class Priority(Enum):
    """Exercise 2: an Enum with values that can be compared."""
    LOW = 1
    MEDIUM = 2
    HIGH = 3

    def __lt__(self, other):
        if not isinstance(other, Priority):
            return NotImplemented
        return self.value < other.value


@dataclass(order=True)
class Task:
    """Exercise 3: tasks sort by priority (highest first, so the sort key is negative), then by title."""
    sort_key: tuple = field(init=False, repr=False)
    title: str = field(compare=False)
    priority: Priority = field(compare=False, default=Priority.MEDIUM)

    def __post_init__(self):
        self.sort_key = (-self.priority.value, self.title)


@dataclass
class Cart:
    """Exercise 5: a cart that keeps quantities per product name."""
    items: dict[str, int] = field(default_factory=dict)

    def add(self, name: str, quantity: int = 1) -> None:
        if quantity < 1:
            raise ValueError("quantity must be at least 1")
        self.items[name] = self.items.get(name, 0) + quantity

    def remove(self, name: str) -> None:
        del self.items[name]

    def total_items(self) -> int:
        return sum(self.items.values())
