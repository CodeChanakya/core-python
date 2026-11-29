import contextlib
import io
import sys
import tempfile
import textwrap
from pathlib import Path

import pytest

TESTS = textwrap.dedent("""
    def total_with_tax(price):
        return price                      # the bug: tax was never added

    def test_total_with_tax_forgot_to_assert():
        total_with_tax(100)

    def test_total_with_tax_checked():
        assert total_with_tax(100) == 107.25
""")


class Collect:
    def __init__(self):
        self.results = []

    def pytest_runtest_logreport(self, report):
        if report.when == "call":
            self.results.append((report.nodeid.split("::")[1], report.outcome))


with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "test_tax.py"
    path.write_text(TESTS, encoding="utf-8")
    collect = Collect()
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        pytest.main(["-q", "-p", "no:cacheprovider", str(path)], plugins=[collect])
    for name, outcome in collect.results:
        print(f"{outcome:<7} {name}")
    print("The code is wrong, yet the first test is green: a test with no assert checks nothing.")
