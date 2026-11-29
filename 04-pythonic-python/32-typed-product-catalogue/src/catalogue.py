"""A product catalogue built from dataclasses, an Enum and type hints."""
from dataclasses import dataclass, field, replace, asdict
from enum import Enum


class Category(Enum):
    """A short, agreed list. Anything else is an error, not a typo that spreads."""
    BOOKS = "books"
    TOYS = "toys"
    FOOD = "food"
    TOOLS = "tools"

    @classmethod
    def parse(cls, text: str) -> "Category":
        """Turn user text such as ' Books ' into Category.BOOKS."""
        try:
            return cls(text.strip().lower())
        except ValueError:
            allowed = ", ".join(sorted(member.value for member in cls))
            raise ValueError(f"unknown category {text!r}; choose from {allowed}") from None


@dataclass(frozen=True, order=True)
class Product:
    """frozen=True: cannot be changed after creation. order=True: products sort by the fields, in order."""
    price_cents: int                       # money as whole cents, so there is no 0.1 + 0.2 problem
    name: str
    category: Category = field(compare=False)
    tags: tuple[str, ...] = field(default=(), compare=False)
    sku: str | None = field(default=None, compare=False)

    def __post_init__(self):
        """Runs right after __init__. The place for checks that the type hints cannot enforce."""
        if not isinstance(self.price_cents, int) or isinstance(self.price_cents, bool):
            raise TypeError("price_cents must be an int")
        if self.price_cents < 0:
            raise ValueError("price cannot be negative")
        if not self.name.strip():
            raise ValueError("name cannot be empty")

    @property
    def price(self) -> str:
        return f"${self.price_cents // 100}.{self.price_cents % 100:02d}"

    def discounted(self, percent: int) -> "Product":
        """A new product with the price reduced. The original is untouched."""
        if not 0 <= percent <= 100:
            raise ValueError("percent must be between 0 and 100")
        return replace(self, price_cents=self.price_cents * (100 - percent) // 100)

    def describe(self) -> str:
        return f"{self.name} ({self.category.value}) {self.price}"


@dataclass
class Catalogue:
    """A normal (mutable) dataclass. The list needs field(default_factory=list), never a bare []."""
    products: list[Product] = field(default_factory=list)

    def add(self, product: Product) -> None:
        if any(p.name == product.name for p in self.products):
            raise ValueError(f"{product.name} is already in the catalogue")
        self.products.append(product)

    def by_category(self, category: Category) -> list[Product]:
        return sorted(p for p in self.products if p.category is category)

    def cheaper_than(self, limit_cents: int) -> list[Product]:
        return sorted(p for p in self.products if p.price_cents < limit_cents)

    def find(self, name: str) -> Product | None:
        for product in self.products:
            if product.name == name:
                return product
        return None

    def total_value_cents(self) -> int:
        return sum(p.price_cents for p in self.products)

    def count_by_category(self) -> dict[Category, int]:
        counts: dict[Category, int] = {}
        for product in self.products:
            counts[product.category] = counts.get(product.category, 0) + 1
        return counts

    def with_tag(self, tag: str) -> list[Product]:
        return sorted(p for p in self.products if tag in p.tags)


def from_row(row: dict[str, str]) -> Product:
    """Build a Product from text fields, such as a row read from a file."""
    return Product(
        price_cents=round(float(row["price"]) * 100),
        name=row["name"],
        category=Category.parse(row["category"]),
        tags=tuple(t for t in row.get("tags", "").split(";") if t),
        sku=row.get("sku") or None,
    )


def to_dict(product: Product) -> dict:
    """asdict turns a dataclass into a plain dict. The Enum is turned into its text for easy saving."""
    data = asdict(product)
    data["category"] = product.category.value
    return data
