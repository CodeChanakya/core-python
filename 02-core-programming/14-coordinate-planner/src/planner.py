"""Points on a grid, held as tuples."""
from collections import namedtuple
from math import sqrt

Stop = namedtuple("Stop", ["name", "x", "y"])     # a tuple whose items have names

ORIGIN = (0, 0)


def distance(a, b):
    """Straight-line distance between two (x, y) points."""
    ax, ay = a                      # unpacking: the tuple is split into two names
    bx, by = b
    return sqrt((ax - bx) ** 2 + (ay - by) ** 2)


def manhattan(a, b):
    """Distance along the streets: across, then up."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def midpoint(a, b):
    """The point halfway between two points, as a new tuple."""
    return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)


def move(point, dx, dy):
    """Tuples cannot change, so 'moving' a point means making a new one."""
    x, y = point
    return (x + dx, y + dy)


def swap_axes(point):
    """(x, y) becomes (y, x)."""
    x, y = point
    x, y = y, x                     # the right side is packed into a tuple first, then unpacked
    return (x, y)


def min_max(values):
    """Return the smallest and the largest value together. A function can return a tuple."""
    return min(values), max(values)


def bounding_box(points):
    """The two corners of the smallest rectangle that holds every point."""
    xs = [x for x, _ in points]
    ys = [y for _, y in points]
    low_x, high_x = min_max(xs)
    low_y, high_y = min_max(ys)
    return (low_x, low_y), (high_x, high_y)


def nearest(start, stops):
    """The stop closest to `start`. Returns the Stop, or raises if there are none."""
    if not stops:
        raise ValueError("no stops to choose from")
    return min(stops, key=lambda stop: distance(start, (stop.x, stop.y)))


def route_length(start, stops):
    """Length of the walk start -> each stop in order."""
    total = 0.0
    here = start
    for stop in stops:
        there = (stop.x, stop.y)
        total += distance(here, there)
        here = there
    return total


def first_and_rest(items):
    """Star unpacking: the first item, then a list of everything else."""
    first, *rest = items
    return first, rest


def visit_counts(points):
    """Count visits per point. A tuple can be a dictionary key; a list cannot."""
    counts = {}
    for point in points:
        counts[point] = counts.get(point, 0) + 1
    return counts
