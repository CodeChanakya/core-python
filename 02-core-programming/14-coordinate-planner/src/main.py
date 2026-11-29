"""Four stops and a route."""
import planner
from planner import ORIGIN, Stop

STOPS = [
    Stop("Library", 3, 4),
    Stop("Market", 6, 8),
    Stop("Station", 1, 1),
    Stop("Park", 10, 2),
]


def main():
    point = (3, 4)
    x, y = point
    print("Point:", point, "-> x is", x, "and y is", y)
    print("Type:", type(point).__name__, "| length:", len(point))
    print("Distance to the origin:", planner.distance(ORIGIN, point))
    print("Manhattan distance:", planner.manhattan(ORIGIN, point))
    print("Midpoint of the origin and (3, 4):", planner.midpoint(ORIGIN, point))
    print("Moved by (2, -1):", planner.move(point, 2, -1), "| original:", point)
    print("Axes swapped:", planner.swap_axes(point))
    print()

    print("Stops:")
    for stop in STOPS:
        print(f"  {stop.name:<8} at ({stop.x}, {stop.y})")
    closest = planner.nearest(ORIGIN, STOPS)
    print("Nearest to the origin:", closest.name)
    print(f"Walking all four in order: {planner.route_length(ORIGIN, STOPS):.2f}")
    print("A Stop is still a tuple:", STOPS[0], "| first item:", STOPS[0][0])
    print()

    coords = [(s.x, s.y) for s in STOPS]
    print("Bounding box:", planner.bounding_box(coords))
    first, rest = planner.first_and_rest(STOPS)
    print("First stop:", first.name, "| others:", [s.name for s in rest])
    print("Visits:", sorted(planner.visit_counts([(1, 1), (2, 2), (1, 1)]).items()))
    print()

    a, b = 1, 2
    a, b = b, a
    print("Swapped without a temporary variable:", a, b)
    single = (5,)
    print("A one-item tuple needs a comma:", single, "| without it:", type((5)).__name__)


if __name__ == "__main__":
    main()
