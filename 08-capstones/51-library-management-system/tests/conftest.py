"""Which code is tested? By default the reference solution in src/. To test YOUR code:   LIBRARY_SRC=starter python3 -m pytest -q"""
import os
import sys
from datetime import date
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / os.environ.get("LIBRARY_SRC", "src")))

from library import Library, at  # noqa: E402


def make_isbn(prefix12):
    """A valid ISBN-13 from 12 digits, computed here independently of the code under test."""
    total = sum(int(digit) * (3 if index % 2 else 1) for index, digit in enumerate(prefix12))
    return prefix12 + str((10 - total % 10) % 10)


PYTHON = make_isbn("978111111111")
SQL = make_isbn("978222222222")
RUST = make_isbn("978333333333")
GO = make_isbn("978444444444")


@pytest.fixture
def clock():
    return at(2026, 6, 1)


@pytest.fixture
def library(clock):
    """A library with 4 titles (PYTHON has 2 copies, the others 1) and 4 members (ids 1 to 4)."""
    shelf = Library(today=clock)
    shelf.add_book(PYTHON, "Learn Python", "A. Writer", copies=2)
    shelf.add_book(SQL, "SQL for Testers", "B. Author")
    shelf.add_book(RUST, "Rust in Action", "C. Coder")
    shelf.add_book(GO, "Go Basics", "A. Writer")
    for name in ("Asha", "Ravi", "Meera", "Dev"):
        shelf.add_member(name)
    return shelf


@pytest.fixture
def today():
    return date(2026, 6, 1)
