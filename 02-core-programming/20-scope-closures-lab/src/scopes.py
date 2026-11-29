"""Experiments with where names live. Each function shows one rule."""

visits = 0                 # a module-level name: visible in every function of this file
LIMIT = 100


def read_global():
    """Reading a global needs nothing special."""
    return visits + LIMIT


def increment_global():
    """To REASSIGN a global from inside a function you must declare it with `global`."""
    global visits
    visits += 1
    return visits


def show_shadowing():
    """A local name hides a global one of the same name; the global is untouched.
    Returns (local value seen inside, global value seen inside through globals())."""
    LIMIT = 5                              # a NEW local name, not the global LIMIT
    return LIMIT, globals()["LIMIT"]


def local_stays_local():
    """Names made inside a function are gone when it returns."""
    secret = 42
    return secret


def make_counter(start=0):
    """Returns a function that remembers `count` between calls. That memory is a closure."""
    count = start

    def tick():
        nonlocal count                     # reassign the ENCLOSING name, not a new local one
        count += 1
        return count

    return tick


def make_multiplier(factor):
    """The inner function remembers `factor` even after make_multiplier has finished."""
    def multiply(number):
        return number * factor
    return multiply


def make_limiter(max_calls):
    """A function that works `max_calls` times and then refuses."""
    used = 0

    def guarded():
        nonlocal used
        if used >= max_calls:
            raise RuntimeError("limit reached")
        used += 1
        return max_calls - used            # calls left

    return guarded


def make_logger(prefix):
    """Closures can share a list without nonlocal, because the list is changed, not reassigned."""
    lines = []

    def log(message):
        lines.append(f"[{prefix}] {message}")   # changing the list: no nonlocal needed
        return list(lines)

    return log


def wrong_functions():
    """The late-binding trap: every function looks up `n` when it is CALLED, by which time the loop is over."""
    functions = []
    for n in range(3):
        functions.append(lambda: n)
    return [f() for f in functions]        # [2, 2, 2]


def right_functions():
    """The fix: bind the current value now, as a default argument."""
    functions = []
    for n in range(3):
        functions.append(lambda n=n: n)
    return [f() for f in functions]        # [0, 1, 2]


def builtin_shadow():
    """Shadowing a built-in name works, and hides the real one inside this function only."""
    len = "not a function now"
    return len


def which_scope():
    """The LEGB lookup order: Local, Enclosing, Global, Built-in. Returns what each level gives."""
    name = "enclosing"

    def inner():
        return name, LIMIT, len("abc")      # name from E, LIMIT from G, len from B

    return inner()
