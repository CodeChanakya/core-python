from dataclasses import dataclass

try:
    @dataclass
    class Item:
        name: str = "unnamed"
        price: int
except TypeError as error:
    print("TypeError:", error)
