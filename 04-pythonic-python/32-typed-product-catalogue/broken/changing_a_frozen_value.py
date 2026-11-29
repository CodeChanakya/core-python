from dataclasses import dataclass

@dataclass(frozen=True)
class Point:
    x: int
    y: int

p = Point(1, 2)
try:
    p.x = 10
except Exception as error:
    print(type(error).__name__ + ":", error)
