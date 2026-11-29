import contextlib
import io
import sys
import tempfile
import textwrap
from pathlib import Path

import pytest

TESTS = textwrap.dedent("""
    CART = []          # one list shared by every test: this is the mistake

    def test_add_a_pen():
        CART.append("pen")
        assert len(CART) == 1

    def test_add_a_book():
        CART.append("book")
        assert len(CART) == 1
""")


class Collect:
    def __init__(self):
        self.results = []

    def pytest_runtest_logreport(self, report):
        if report.when == "call":
            self.results.append((report.nodeid.split("::")[1], report.outcome))


def run(path, selection=""):
    sys.modules.pop("test_shared", None)             # forget the earlier import, so the list starts empty
    collect = Collect()
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        pytest.main(["-q", "-p", "no:cacheprovider", str(path) + selection], plugins=[collect])
    return collect.results


with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "test_shared.py"
    path.write_text(TESTS, encoding="utf-8")
    print("both tests, in order   :", run(path))
    print("the book test by itself:", run(path, "::test_add_a_book"))
    print("Same test, same code: it passes or fails depending on what ran before it.")
