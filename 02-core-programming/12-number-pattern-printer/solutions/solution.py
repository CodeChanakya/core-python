"""Worked answers to exercises 1, 3 and 5."""


def reverse_triangle(rows):
    """Exercise 1: the triangle upside down, widest row first."""
    return ["*" * row for row in range(rows, 0, -1)]


def diamond(size):
    """Exercise 3: a pyramid of `size` rows followed by the same pyramid upside down, without repeating the middle."""
    top = []
    for row in range(1, size + 1):
        top.append(" " * (size - row) + "*" * (2 * row - 1))
    return top + top[-2::-1]


def count_collatz_steps(start, limit=1000):
    """Exercise 5: steps to reach 1, giving up with ValueError after `limit` steps."""
    steps = 0
    n = start
    while n != 1:
        if steps >= limit:
            raise ValueError("too many steps")
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        steps += 1
    return steps
