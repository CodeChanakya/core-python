"""Worked answers to exercises 2, 3 and 5."""
import functools


def call_log(function):
    """Exercise 2: keep every call's arguments and result on the function as `.history`."""
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        result = function(*args, **kwargs)
        wrapper.history.append((args, kwargs, result))
        return result

    wrapper.history = []
    return wrapper


def repeat(times):
    """Exercise 3: call the function `times` times and return the list of results."""
    def decorator(function):
        @functools.wraps(function)
        def wrapper(*args, **kwargs):
            return [function(*args, **kwargs) for _ in range(times)]
        return wrapper
    return decorator


def limit_calls(maximum):
    """Exercise 5: allow only `maximum` calls, then raise RuntimeError."""
    def decorator(function):
        used = 0

        @functools.wraps(function)
        def wrapper(*args, **kwargs):
            nonlocal used
            if used >= maximum:
                raise RuntimeError(f"{function.__name__} may be called only {maximum} times")
            used += 1
            return function(*args, **kwargs)
        return wrapper
    return decorator
