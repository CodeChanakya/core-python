from dataclasses import dataclass

try:
    @dataclass
    class Basket:
        items: list = []
except ValueError as error:
    print("ValueError:", error)
