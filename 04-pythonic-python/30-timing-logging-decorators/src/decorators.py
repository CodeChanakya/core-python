"""Decorators: functions that take a function and return a better one."""
import functools
import time


class FakeClock:
    """A clock that moves forward by a fixed step every time it is read, so timings are predictable."""

    def __init__(self, step=0.5):
        self.now = 0.0
        self.step = step

    def __call__(self):
        value = self.now
        self.now += self.step
        return value


def timed(clock=time.perf_counter, report=print):
    """Report how long each call takes. Three layers: timed(...) -> decorator -> wrapper."""
    def decorator(function):
        @functools.wraps(function)                 # copy name and docstring onto the wrapper
        def wrapper(*args, **kwargs):              # accept any arguments, pass them all on
            start = clock()
            result = function(*args, **kwargs)
            report(f"{function.__name__} took {clock() - start:.2f}s")
            return result                          # forget this line and every call returns None
        return wrapper
    return decorator


def logged(sink):
    """Record each call and its result (or its error) in `sink`, a list."""
    def decorator(function):
        @functools.wraps(function)
        def wrapper(*args, **kwargs):
            shown = ", ".join([repr(a) for a in args] + [f"{k}={v!r}" for k, v in kwargs.items()])
            try:
                result = function(*args, **kwargs)
            except Exception as error:
                sink.append(f"{function.__name__}({shown}) raised {type(error).__name__}: {error}")
                raise                              # log it, then let it continue
            sink.append(f"{function.__name__}({shown}) -> {result!r}")
            return result
        return wrapper
    return decorator


def retry(times=3, exceptions=(Exception,)):
    """Call the function again if it raises one of `exceptions`, up to `times` attempts in all.
    The last error is raised if every attempt fails."""
    if times < 1:
        raise ValueError("times must be 1 or more")

    def decorator(function):
        @functools.wraps(function)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return function(*args, **kwargs)
                except exceptions:
                    if attempt == times:
                        raise
        wrapper.attempts_allowed = times
        return wrapper
    return decorator


def memoize(function):
    """Remember answers by arguments. No brackets needed when used: @memoize.
    Only for functions whose answer depends on nothing but their arguments."""
    cache = {}

    @functools.wraps(function)
    def wrapper(*args):
        if args not in cache:
            cache[args] = function(*args)
        return cache[args]

    wrapper.cache = cache                          # expose the cache so tests and users can inspect it
    return wrapper


def count_calls(function):
    """Count how many times the function has been called."""
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return function(*args, **kwargs)

    wrapper.calls = 0
    return wrapper


def positive_arguments(function):
    """Refuse any number argument that is zero or negative."""
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        for value in list(args) + list(kwargs.values()):
            if isinstance(value, (int, float)) and value <= 0:
                raise ValueError(f"{function.__name__}: arguments must be positive, got {value}")
        return function(*args, **kwargs)
    return wrapper


def without_wraps(function):
    """The same wrapper WITHOUT functools.wraps, to show what is lost."""
    def wrapper(*args, **kwargs):
        return function(*args, **kwargs)
    return wrapper
