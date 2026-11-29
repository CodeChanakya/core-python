"""Decorates a few small functions and shows what each decorator records."""
import functools

import decorators as d


def main():
    print("1. Timing, with a fake clock that moves 0.5 seconds per reading")
    lines = []

    @d.timed(clock=d.FakeClock(0.5), report=lines.append)
    def add(a, b):
        """Add two numbers."""
        return a + b

    print("   add(2, 3) =", add(2, 3))
    print("   report   :", lines)
    print("   name and docstring survive:", add.__name__, "|", add.__doc__)
    print()

    print("2. Logging every call")
    log = []

    @d.logged(log)
    def divide(a, b):
        return a / b

    divide(10, 4)
    divide(a=9, b=3)
    try:
        divide(1, 0)
    except ZeroDivisionError:
        pass
    for line in log:
        print("   ", line)
    print()

    print("3. Retrying a flaky function")
    state = {"calls": 0}

    @d.retry(times=3, exceptions=(ConnectionError,))
    def flaky():
        state["calls"] += 1
        if state["calls"] < 3:
            raise ConnectionError("network down")
        return "connected"

    print("   result:", flaky(), "after", state["calls"], "attempts")
    state["calls"] = -10

    try:
        flaky()
    except ConnectionError:
        print("   a function that never succeeds: error raised after", flaky.attempts_allowed, "more attempts")
    print()

    print("4. Remembering answers")

    @d.count_calls
    def slow_square(n):
        return n * n

    fast_square = d.memoize(slow_square)
    print("   squares:", [fast_square(n) for n in (4, 4, 4, 5, 5)])
    print("   slow_square really ran", slow_square.calls, "times; cached keys:", sorted(fast_square.cache))
    print()

    @d.memoize
    def fib(n):
        return n if n < 2 else fib(n - 1) + fib(n - 2)

    print("   fib(60) =", fib(60), "(instant, because each value is computed once)")
    cached = functools.lru_cache(maxsize=None)(lambda n: n * n)
    cached(3), cached(3), cached(4)
    print("   functools.lru_cache says:", cached.cache_info())
    print()

    print("5. Checking arguments, and stacking")

    @d.positive_arguments
    def area(width, height):
        return width * height

    print("   area(3, 4) =", area(3, 4))
    try:
        area(3, -1)
    except ValueError as error:
        print("   refused:", error)

    stack = []

    @d.logged(stack)
    @d.positive_arguments
    def volume(a, b, c):
        return a * b * c

    volume(2, 3, 4)
    try:
        volume(2, 0, 4)
    except ValueError:
        pass
    print("   stacked, the outer one logs what the inner one raises:", stack)
    print()

    print("6. Why functools.wraps matters")

    @d.without_wraps
    def greet():
        """Say hello."""

    print("   without wraps:", greet.__name__, "|", greet.__doc__)
    print("   with wraps   :", add.__name__, "|", add.__doc__)
    print("   the original is still reachable:", add.__wrapped__(10, 1))


if __name__ == "__main__":
    main()
