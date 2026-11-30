import pytest

from conftest import GO, PYTHON, SQL
from library import AlreadyBorrowed, NoCopyAvailable, NotReservable


def test_you_cannot_reserve_what_is_free(library):
    with pytest.raises(NotReservable, match="borrow"):
        library.reserve(1, SQL)


def test_places_are_numbered_from_one(library):
    library.borrow(1, SQL)
    assert library.reserve(2, SQL) == 1
    assert library.reserve(3, SQL) == 2
    assert library.queue_position(2, SQL) == 1 and library.queue_position(3, SQL) == 2 and library.queue_position(4, SQL) is None


def test_reserving_twice_is_refused(library):
    library.borrow(1, SQL)
    library.reserve(2, SQL)
    with pytest.raises(NotReservable, match="already waiting"):
        library.reserve(2, SQL)


def test_you_cannot_reserve_a_book_you_have(library):
    library.borrow(1, SQL)
    with pytest.raises(AlreadyBorrowed):
        library.reserve(1, SQL)


def test_a_returned_copy_is_held_for_the_first_in_line(library):
    library.borrow(1, SQL)
    library.reserve(2, SQL)
    library.reserve(3, SQL)
    library.return_book(1, SQL)
    with pytest.raises(NoCopyAvailable):
        library.borrow(4, SQL)                                # a stranger cannot take it
    with pytest.raises(NoCopyAvailable):
        library.borrow(3, SQL)                                # nor can the second in line
    assert library.borrow(2, SQL).member_id == 2
    assert library.queue_position(2, SQL) is None and library.queue_position(3, SQL) == 1


def test_a_stranger_cannot_reserve_into_the_middle_of_a_free_copy(library):
    library.borrow(1, SQL)
    library.reserve(2, SQL)
    library.return_book(1, SQL)
    with pytest.raises(NotReservable):                        # the copy is free for member 2, but for member 3 it is held, so 3 may queue
        library.reserve(2, SQL)
    assert library.reserve(3, SQL) == 2


def test_two_free_copies_serve_the_first_two_in_line(library):
    library.borrow(1, PYTHON)
    library.borrow(2, PYTHON)
    assert library.reserve(3, PYTHON) == 1
    assert library.reserve(4, PYTHON) == 2
    library.return_book(1, PYTHON)
    library.return_book(2, PYTHON)
    assert library.borrow(4, PYTHON).member_id == 4           # place 2 is within the 2 free copies
    assert library.borrow(3, PYTHON).member_id == 3


def test_with_a_spare_copy_beyond_the_queue_anyone_may_borrow(library):
    library.borrow(1, PYTHON)
    library.borrow(2, PYTHON)
    library.reserve(3, PYTHON)
    library.return_book(1, PYTHON)                            # 1 free copy, 1 person waiting: held
    with pytest.raises(NoCopyAvailable):
        library.borrow(4, PYTHON)
    library.return_book(2, PYTHON)                            # 2 free copies, 1 waiting: one is spare
    assert library.borrow(4, PYTHON).member_id == 4
    assert library.borrow(3, PYTHON).member_id == 3


def test_a_queue_for_one_book_does_not_affect_another(library):
    library.borrow(1, SQL)
    library.reserve(2, SQL)
    assert library.borrow(3, GO).member_id == 3


def test_the_queue_is_untouched_by_a_refused_borrow(library):
    library.borrow(1, SQL)
    library.reserve(2, SQL)
    library.reserve(3, SQL)
    with pytest.raises(NoCopyAvailable):
        library.borrow(3, SQL)
    assert library.queue_position(2, SQL) == 1 and library.queue_position(3, SQL) == 2
