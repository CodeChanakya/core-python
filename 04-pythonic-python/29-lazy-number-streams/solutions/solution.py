"""Worked answers to exercises 2, 3 and 5."""


def every_nth(stream, n):
    """Exercise 2: the 1st, (n+1)th, (2n+1)th ... values of a stream."""
    if n < 1:
        raise ValueError("n must be 1 or more")
    for index, value in enumerate(stream):
        if index % n == 0:
            yield value


def pairs(stream):
    """Exercise 3: overlapping neighbours: 1, 2, 3, 4 -> (1, 2), (2, 3), (3, 4)."""
    previous = None
    first = True
    for value in stream:
        if not first:
            yield (previous, value)
        previous, first = value, False


def collatz(start):
    """Exercise 5: the Collatz chain as a generator, ending with 1."""
    if start < 1:
        raise ValueError("start must be 1 or more")
    value = start
    while True:
        yield value
        if value == 1:
            return
        value = value // 2 if value % 2 == 0 else 3 * value + 1
