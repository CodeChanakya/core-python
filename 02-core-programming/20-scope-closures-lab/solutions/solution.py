"""Worked answers to exercises 2, 3 and 5."""


def make_accumulator(start=0):
    """Exercise 2: each call adds its argument to a running total and returns the total."""
    total = start

    def add(amount):
        nonlocal total
        total += amount
        return total

    return add


def make_adders(numbers):
    """Exercise 3: one function per number, each adding its own number. Avoids the loop trap."""
    return [lambda x, n=n: x + n for n in numbers]


def once(function):
    """Exercise 5: returns a function that runs `function` the first time only, then repeats that result."""
    done = False
    result = None

    def wrapper(*args, **kwargs):
        nonlocal done, result
        if not done:
            result = function(*args, **kwargs)
            done = True
        return result

    return wrapper
