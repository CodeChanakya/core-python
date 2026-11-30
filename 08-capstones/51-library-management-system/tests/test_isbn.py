import pytest

from conftest import make_isbn
from library import InvalidISBN, check_digit, normalize_isbn


@pytest.mark.parametrize("first12, digit", [("978013110362", 7), ("978030640615", 7), ("978000000000", 2), ("979000000000", 1),
                                            ("978111111111", int(make_isbn("978111111111")[-1]))])
def test_check_digit(first12, digit):
    assert check_digit(first12) == digit


@pytest.mark.parametrize("prefix", ["978123456789", "978987654321", "979100000000", "978555555555", "978012345678"])
def test_check_digit_matches_an_independent_calculation(prefix):
    assert str(check_digit(prefix)) == make_isbn(prefix)[-1]


@pytest.mark.parametrize("text", ["9780131103627", "978-0-13-110362-7", "978 0 13 110362 7", "9780131103627 ", "978-0306406157"])
def test_good_isbns(text):
    assert normalize_isbn(text).isdigit() and len(normalize_isbn(text)) == 13


def test_normalising_removes_hyphens_and_spaces():
    assert normalize_isbn("978-0-13-110362-7") == "9780131103627"
    assert normalize_isbn("978 0 13 110362 7") == "9780131103627"


@pytest.mark.parametrize("text", ["9780131103628", "9780131103620", "978013110362", "97801311036277", "", "abcdefghijklmn", "978-0-13-11036X-7",
                                  "978013110362７", "978013110362x", None, 9780131103627, ["9780131103627"]])
def test_bad_isbns(text):
    with pytest.raises(InvalidISBN):
        normalize_isbn(text)
