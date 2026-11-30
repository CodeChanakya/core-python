from datetime import date

import pytest

from conftest import GO, PYTHON, RUST, SQL
from library import NotBorrowed, RenewNotAllowed


def test_renewing_adds_seven_days_to_the_old_due_date(clock, library):
    library.borrow(1, SQL)                                    # due 15 June
    clock.advance(10)
    renewed = library.renew(1, SQL)
    assert renewed.due == date(2026, 6, 22) and renewed.renewals == 1 and renewed.borrowed == date(2026, 6, 1)
    assert library.loans_of(1)[0].due == date(2026, 6, 22)


def test_renewing_on_the_due_date_is_allowed_and_a_day_later_is_not(clock, library):
    library.borrow(1, SQL)
    library.borrow(2, GO)
    clock.advance(14)
    assert library.renew(1, SQL).due == date(2026, 6, 22)
    clock.advance(1)
    with pytest.raises(RenewNotAllowed, match="overdue"):
        library.renew(2, GO)


def test_only_one_renewal(library):
    library.borrow(1, SQL)
    library.renew(1, SQL)
    with pytest.raises(RenewNotAllowed, match="only once"):
        library.renew(1, SQL)
    assert library.loans_of(1)[0].due == date(2026, 6, 22)


def test_no_renewal_when_someone_is_waiting(library):
    library.borrow(1, SQL)
    library.reserve(2, SQL)
    with pytest.raises(RenewNotAllowed, match="waiting"):
        library.renew(1, SQL)


def test_a_waiting_list_for_another_book_does_not_matter(library):
    library.borrow(1, SQL)
    library.borrow(2, GO)
    library.reserve(3, GO)
    assert library.renew(1, SQL).renewals == 1


def test_renewing_a_book_you_do_not_have(library):
    with pytest.raises(NotBorrowed):
        library.renew(1, SQL)


def test_a_renewed_loan_is_fined_from_the_new_due_date(clock, library):
    library.borrow(1, SQL)
    library.renew(1, SQL)                                     # due 22 June
    clock.advance(23)                                         # 24 June: 2 days late
    assert library.return_book(1, SQL) == 50


def test_search_by_title_and_author(library):
    assert [book.title for book in library.search("PYTHON")] == ["Learn Python"]
    assert [book.title for book in library.search("a. writer")] == ["Go Basics", "Learn Python"]
    assert library.search("zzz") == []
    assert len(library.search("")) == 4


def test_the_overdue_report(clock, library):
    library.borrow(1, SQL)                                    # due 15 June
    clock.advance(2)
    library.borrow(2, GO)                                     # due 17 June
    library.borrow(3, RUST)                                   # due 17 June
    library.borrow(4, PYTHON)                                 # due 17 June
    assert library.overdue_report() == []
    clock.advance(14)                                         # 17 June
    assert library.overdue_report() == [("Asha", "SQL for Testers", 2)]
    clock.advance(3)                                          # 20 June
    assert library.overdue_report() == [("Asha", "SQL for Testers", 5), ("Dev", "Learn Python", 3), ("Meera", "Rust in Action", 3),
                                        ("Ravi", "Go Basics", 3)]


def test_the_overdue_report_can_look_at_another_day(library):
    library.borrow(1, SQL)
    assert library.overdue_report(on=date(2026, 6, 15)) == []
    assert library.overdue_report(on=date(2026, 6, 16)) == [("Asha", "SQL for Testers", 1)]


def test_a_returned_book_leaves_the_report(clock, library):
    library.borrow(1, SQL)
    clock.advance(30)
    library.return_book(1, SQL)
    assert library.overdue_report() == []


def test_a_whole_day_in_the_life(clock, library):
    """Borrow, queue, return, renew, fine and pay, all together."""
    library.borrow(1, SQL)
    assert library.reserve(2, SQL) == 1
    clock.advance(20)                                         # 6 days late
    assert library.return_book(1, SQL) == 150
    assert library.borrow(2, SQL).due == date(2026, 7, 5)
    assert library.pay_fine(1, 150) == 0
    assert library.borrow(1, PYTHON).member_id == 1
