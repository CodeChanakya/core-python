from datetime import date

import pytest

from conftest import GO, PYTHON, RUST, SQL, make_isbn
from library import (AlreadyBorrowed, FineError, InvalidISBN, Library, LibraryError, LimitReached, NoCopyAvailable, UnknownBook,
                      UnknownMember)


def test_add_book_returns_the_normalised_isbn(library):
    assert library.add_book("978-0-13-110362-7", "The C Programming Language", "K and R") == "9780131103627"


def test_adding_the_same_isbn_adds_copies(library):
    assert library.available(SQL) == 1
    library.add_book(SQL, "SQL for Testers", "B. Author", copies=2)
    assert library.available(SQL) == 3


def test_the_same_isbn_with_another_title_is_refused(library):
    with pytest.raises(LibraryError, match="already registered"):
        library.add_book(SQL, "Something Else", "B. Author")
    assert library.available(SQL) == 1


@pytest.mark.parametrize("title, author, copies", [("", "A", 1), ("T", " ", 1), ("T", "A", 0), ("T", "A", -1), ("T", "A", 1.5), ("T", "A", True)])
def test_bad_books(library, title, author, copies):
    with pytest.raises(LibraryError):
        library.add_book(make_isbn("978777777777"), title, author, copies)


def test_a_bad_isbn_is_refused(library):
    with pytest.raises(InvalidISBN):
        library.add_book("9780131103628", "T", "A")


def test_members_get_numbers_from_one():
    shelf = Library(today=lambda: date(2026, 6, 1))
    assert [shelf.add_member(name) for name in ("Asha", "Ravi")] == [1, 2]


@pytest.mark.parametrize("name", ["", "  ", None, 7])
def test_bad_member_names(name):
    with pytest.raises(LibraryError):
        Library(today=lambda: date(2026, 6, 1)).add_member(name)


def test_borrow_sets_a_due_date_fourteen_days_on(library):
    loan = library.borrow(1, PYTHON)
    assert (loan.member_id, loan.isbn, loan.borrowed, loan.due, loan.renewals) == (1, PYTHON, date(2026, 6, 1), date(2026, 6, 15), 0)
    assert library.available(PYTHON) == 1


def test_the_due_date_crosses_a_month_and_a_year(clock, library):
    clock.advance(30)                                         # 1 July
    assert library.borrow(1, SQL).due == date(2026, 7, 15)
    library.return_book(1, SQL)                               # on time, no fine
    clock.advance((date(2026, 12, 25) - clock()).days)
    assert library.borrow(1, SQL).due == date(2027, 1, 8)


def test_the_isbn_can_be_given_with_hyphens(library):
    library.borrow(1, "-".join([PYTHON[:3], PYTHON[3:4], PYTHON[4:6], PYTHON[6:12], PYTHON[12:]]))
    assert library.available(PYTHON) == 1


def test_two_copies_can_go_to_two_members(library):
    library.borrow(1, PYTHON)
    library.borrow(2, PYTHON)
    assert library.available(PYTHON) == 0
    with pytest.raises(NoCopyAvailable):
        library.borrow(3, PYTHON)


def test_the_same_member_cannot_borrow_the_same_book_twice(library):
    library.borrow(1, PYTHON)
    with pytest.raises(AlreadyBorrowed):
        library.borrow(1, PYTHON)
    assert library.available(PYTHON) == 1


def test_three_books_is_the_limit(library):
    for isbn in (PYTHON, SQL, RUST):
        library.borrow(1, isbn)
    with pytest.raises(LimitReached):
        library.borrow(1, GO)
    assert library.available(GO) == 1 and len(library.loans_of(1)) == 3


def test_returning_one_makes_room_again(library):
    for isbn in (PYTHON, SQL, RUST):
        library.borrow(1, isbn)
    library.return_book(1, SQL)
    assert library.borrow(1, GO).isbn == GO


def test_unknown_book_and_member(library):
    with pytest.raises(UnknownBook):
        library.borrow(1, make_isbn("978999999999"))
    with pytest.raises(UnknownMember):
        library.borrow(99, PYTHON)
    with pytest.raises(UnknownBook):
        library.available(make_isbn("978999999999"))


def test_a_refused_borrow_changes_nothing(library):
    library.borrow(1, SQL)
    before = (library.available(SQL), library.loans_of(2), library.fines_owed(2))
    with pytest.raises(NoCopyAvailable):
        library.borrow(2, SQL)
    assert (library.available(SQL), library.loans_of(2), library.fines_owed(2)) == before


def test_loans_are_sorted_by_due_date_then_isbn(clock, library):
    library.borrow(1, SQL)
    clock.advance(1)
    library.borrow(1, PYTHON)
    library.borrow(1, GO)
    assert [loan.isbn for loan in library.loans_of(1)] == [SQL, *sorted([PYTHON, GO])]


def test_loans_of_an_unknown_member(library):
    with pytest.raises(UnknownMember):
        library.loans_of(99)
    assert library.loans_of(1) == []


def test_payment_errors_are_fine_errors_not_other_errors(library):
    with pytest.raises(FineError):
        library.pay_fine(1, 100)
