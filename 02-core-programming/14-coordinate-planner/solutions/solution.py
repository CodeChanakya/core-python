"""Worked answers to exercises 2, 3 and 6."""
from math import sqrt


def farthest_pair(points):
    """Exercise 2: the two points that are furthest apart, as a tuple of two points."""
    if len(points) < 2:
        raise ValueError("need at least two points")
    best = None
    best_distance = -1.0
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            (ax, ay), (bx, by) = points[i], points[j]
            d = sqrt((ax - bx) ** 2 + (ay - by) ** 2)
            if d > best_distance:
                best, best_distance = (points[i], points[j]), d
    return best


def centroid(points):
    """Exercise 3: the average x and average y, as a tuple."""
    if not points:
        raise ValueError("no points")
    xs, ys = zip(*points)               # zip(*...) turns pairs into a list of xs and a list of ys
    return (sum(xs) / len(xs), sum(ys) / len(ys))


def sort_by_distance(start, points):
    """Exercise 6: the points ordered from nearest to furthest from `start`."""
    sx, sy = start
    return sorted(points, key=lambda p: (p[0] - sx) ** 2 + (p[1] - sy) ** 2)
