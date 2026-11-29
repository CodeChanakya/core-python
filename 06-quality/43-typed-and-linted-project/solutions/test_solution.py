import subprocess
import sys
from pathlib import Path

import pytest

from solution import average, chunks, parse_row, percent_change, unique


def test_average() -> None:
    assert average([1, 2, 6]) == 3
    assert average([2.5]) == 2.5
    assert average([]) is None


@pytest.mark.parametrize("old, new, expected", [(100, 150, 50.0), (200, 100, -50.0), (50, 50, 0.0), (0, 10, None), (0, 0, None)])
def test_percent_change(old: float, new: float, expected: float | None) -> None:
    assert percent_change(old, new) == expected


@pytest.mark.parametrize("items, size, expected", [
    ([1, 2, 3, 4, 5], 2, [[1, 2], [3, 4], [5]]), ([1, 2, 3, 4], 2, [[1, 2], [3, 4]]), ([], 3, []), ("abcde", 5, [["a", "b", "c", "d", "e"]]),
    ([1, 2], 10, [[1, 2]]),
])
def test_chunks(items: list[int] | str, size: int, expected: list[list[object]]) -> None:
    assert chunks(items, size) == expected


def test_chunks_needs_a_positive_size() -> None:
    with pytest.raises(ValueError, match="at least 1"):
        chunks([1], 0)


def test_unique_keeps_the_first_of_each_in_order() -> None:
    assert unique([3, 1, 3, 2, 1]) == [3, 1, 2]
    assert unique("mississippi") == ["m", "i", "s", "p"]
    assert unique([]) == []


def test_parse_row() -> None:
    assert parse_row({"kind": "income", "memo": "Salary", "cents": "250000"}) == {"kind": "income", "memo": "Salary", "cents": 250000}


@pytest.mark.parametrize("raw, message", [
    ({"memo": "x", "cents": "1"}, "missing 'kind'"),
    ({"kind": "income", "cents": "1"}, "missing 'memo'"),
    ({"kind": "gift", "memo": "x", "cents": "1"}, "kind must be"),
    ({"kind": "income", "memo": "x", "cents": "1.5"}, "whole number"),
])
def test_bad_rows(raw: dict[str, str], message: str) -> None:
    with pytest.raises(ValueError, match=message):
        parse_row(raw)


def test_the_solution_passes_mypy_strict(tmp_path: Path) -> None:
    result = subprocess.run([sys.executable, "-m", "mypy", "--strict", "--python-version", "3.12", "--cache-dir", str(tmp_path),
                             "--no-error-summary", str(Path(__file__).with_name("solution.py"))],
                            capture_output=True, text=True, check=False)
    assert result.returncode == 0, result.stdout
