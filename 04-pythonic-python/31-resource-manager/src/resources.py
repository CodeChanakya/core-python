"""Context managers: code that sets something up, and always tidies it up."""
import contextlib
import os
from pathlib import Path


class ManagedResource:
    """The long way: a class with __enter__ and __exit__. Records what happened in `events`."""

    def __init__(self, name, events, suppress_errors=False):
        self.name = name
        self.events = events
        self.suppress_errors = suppress_errors

    def __enter__(self):
        self.events.append(f"open {self.name}")
        return self                              # this is what `as` receives

    def __exit__(self, error_type, error, traceback):
        """Runs when the block ends. The three arguments are None if it ended normally."""
        self.events.append(f"close {self.name}" + (f" (after {error_type.__name__})" if error_type else ""))
        return self.suppress_errors              # True means "I handled it": the error is swallowed


@contextlib.contextmanager
def opened(name, events):
    """The short way: a generator with one yield. Before the yield is __enter__, after it is __exit__."""
    events.append(f"open {name}")
    try:
        yield name                               # the value given to `as`
    finally:                                     # runs on success AND on error
        events.append(f"close {name}")


@contextlib.contextmanager
def timer(clock, results):
    """Measure the block. `clock` is any function returning a number, so tests can fake it."""
    start = clock()
    try:
        yield
    finally:
        results.append(clock() - start)


class Transaction:
    """Changes to a dict are kept if the block succeeds, and undone if it raises: commit or rollback."""

    def __init__(self, data):
        self.data = data
        self._snapshot = None

    def __enter__(self):
        self._snapshot = dict(self.data)         # a copy of the state before the block
        return self.data

    def __exit__(self, error_type, error, traceback):
        if error_type is not None:
            self.data.clear()
            self.data.update(self._snapshot)     # roll back
        return False                             # never hide the error: it still reaches the caller


class Pool:
    """A fixed number of reusable connections. acquire() always gives one back, even after an error."""

    def __init__(self, size):
        self.free = list(range(1, size + 1))
        self.in_use = []

    @contextlib.contextmanager
    def acquire(self):
        if not self.free:
            raise RuntimeError("no free connections")
        connection = self.free.pop(0)
        self.in_use.append(connection)
        try:
            yield connection
        finally:
            self.in_use.remove(connection)
            self.free.append(connection)


@contextlib.contextmanager
def safe_write(path):
    """Write a file so that readers never see half of it. The text goes to a temporary file next to the
    target, and only a block that finishes without error replaces the real file."""
    path = Path(path)
    temporary = path.with_name(path.name + ".tmp")
    try:
        with open(temporary, "w", encoding="utf-8") as file:
            yield file
        os.replace(temporary, path)              # a single, all-or-nothing step
    finally:
        if temporary.exists():                   # only left behind if the block failed
            temporary.unlink()


@contextlib.contextmanager
def ignoring(*error_types):
    """Run the block and ignore the named errors. A smaller version of contextlib.suppress."""
    try:
        yield
    except error_types:
        pass


def capture_output(function, *args):
    """Run a function and return what it printed, as text, using contextlib.redirect_stdout."""
    import io
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        function(*args)
    return buffer.getvalue()


def open_all(names, events):
    """Open any number of resources together and close them in reverse order. ExitStack does the bookkeeping."""
    with contextlib.ExitStack() as stack:
        for name in names:
            stack.enter_context(opened(name, events))
        events.append(f"working with {len(names)}")
