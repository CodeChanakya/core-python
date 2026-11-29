"""Iterators and generators."""


class Countdown:
    """An iterator written by hand. A `for` loop calls iter() once, then next() until StopIteration."""

    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self                       # an iterator is its own iterable

    def __next__(self):
        if self.current <= 0:
            raise StopIteration           # the signal that there is nothing more
        value = self.current
        self.current -= 1
        return value


def countdown(start):
    """The same thing as a generator: the function pauses at yield and resumes on the next request."""
    while start > 0:
        yield start
        start -= 1


def count_from(start=0, step=1):
    """An endless stream. Safe, because nothing is computed until someone asks for the next value."""
    value = start
    while True:
        yield value
        value += step


def fibonacci():
    """0, 1, 1, 2, 3, 5, 8 ... forever."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def primes():
    """2, 3, 5, 7 ... forever. Each candidate is tested against the primes found so far."""
    found = []
    for candidate in count_from(2):
        if all(candidate % p for p in found if p * p <= candidate):
            found.append(candidate)
            yield candidate


def take(count, stream):
    """The first `count` values of any stream, as a list. Stops early, so infinite streams are fine."""
    result = []
    if count <= 0:
        return result
    for value in stream:
        result.append(value)
        if len(result) == count:
            break
    return result


def squares(stream):
    """A stage in a pipeline: takes a stream, gives a stream."""
    return (n * n for n in stream)         # a generator expression: like a comprehension, but lazy


def only(predicate, stream):
    """Keep the values for which predicate(value) is true."""
    for value in stream:
        if predicate(value):
            yield value


def running_total(stream):
    """1, 2, 3, 4 -> 1, 3, 6, 10."""
    total = 0
    for value in stream:
        total += value
        yield total


def chunks(stream, size):
    """Groups of `size` values: [1,2,3,4,5] with size 2 -> [1,2], [3,4], [5]."""
    if size < 1:
        raise ValueError("size must be 1 or more")
    group = []
    for value in stream:
        group.append(value)
        if len(group) == size:
            yield group
            group = []
    if group:
        yield group


def flatten(nested):
    """[[1, 2], [3], []] -> 1, 2, 3. `yield from` hands over to another iterable."""
    for inner in nested:
        yield from inner


def moving_average():
    """A generator that also RECEIVES values with send(). Prime it with next() first."""
    total, count = 0, 0
    average = None
    while True:
        value = yield average              # gives out the average, then waits for the next value
        total += value
        count += 1
        average = total / count


def noisy(stream, log):
    """Passes values through unchanged, but records each one as it is asked for. Shows laziness."""
    for value in stream:
        log.append(value)
        yield value
