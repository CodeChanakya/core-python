import pytest

from conftest import PYTHON, SQL
from library import BorrowingBlocked, FineError, NotBorrowed


@pytest.mark.parametrize("days, fine", [(0, 0), (1, 0), (13, 0), (14, 0), (15, 25), (16, 50), (20, 150), (54, 1000), (55, 1000), (400, 1000)])
def test_the_fine_for_returning_after_some_days(clock, library, days, fine):
    library.borrow(1, SQL)
    clock.advance(days)
    assert library.return_book(1, SQL) == fine
    assert library.fines_owed(1) == fine


def test_fines_add_up_over_several_returns(clock, library):
    library.borrow(1, SQL)
    clock.advance(16)                                         # 2 days late: 50
    library.return_book(1, SQL)
    library.borrow(1, SQL)
    clock.advance(18)                                         # 4 days late: 100
    library.return_book(1, SQL)
    assert library.fines_owed(1) == 150


def test_returning_a_book_you_do_not_have(library):
    with pytest.raises(NotBorrowed):
        library.return_book(1, SQL)
    library.borrow(2, SQL)
    with pytest.raises(NotBorrowed):
        library.return_book(1, SQL)
    assert library.available(SQL) == 0


def test_a_returned_copy_can_be_borrowed_again(library):
    library.borrow(1, SQL)
    library.return_book(1, SQL)
    assert library.borrow(2, SQL).member_id == 2


def test_owing_less_than_five_pounds_does_not_block(clock, library):
    library.borrow(1, SQL)
    clock.advance(14 + 19)                                    # 19 days late: 475
    library.return_book(1, SQL)
    assert library.fines_owed(1) == 475
    assert library.borrow(1, SQL).member_id == 1


def test_owing_exactly_five_blocks(clock, library):
    library.borrow(1, SQL)
    clock.advance(14 + 20)                                    # 20 days late: 500
    library.return_book(1, SQL)
    with pytest.raises(BorrowingBlocked):
        library.borrow(1, PYTHON)
    assert library.available(PYTHON) == 2


def test_paying_part_unblocks_when_under_the_limit(clock, library):
    library.borrow(1, SQL)
    clock.advance(14 + 30)
    library.return_book(1, SQL)
    assert library.fines_owed(1) == 750
    assert library.pay_fine(1, 250) == 500
    with pytest.raises(BorrowingBlocked):
        library.borrow(1, SQL)
    assert library.pay_fine(1, 1) == 499
    assert library.borrow(1, SQL).member_id == 1


def test_paying_in_full(clock, library):
    library.borrow(1, SQL)
    clock.advance(14 + 10)
    library.return_book(1, SQL)
    assert library.pay_fine(1, 250) == 0


@pytest.mark.parametrize("cents", [0, -5, 1.5, "100", None, True, 10_001])
def test_bad_payments(clock, library, cents):
    library.borrow(1, SQL)
    clock.advance(14 + 10)
    library.return_book(1, SQL)
    with pytest.raises(FineError):
        library.pay_fine(1, cents)
    assert library.fines_owed(1) == 250


def test_the_block_is_per_member(clock, library):
    library.borrow(1, SQL)
    clock.advance(14 + 40)
    library.return_book(1, SQL)
    assert library.borrow(2, SQL).member_id == 2
