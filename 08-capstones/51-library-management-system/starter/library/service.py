"""YOUR JOB: build the Library class so that every test in tests/ passes. Run them with:   LIBRARY_SRC=starter python3 -m pytest -q

THE RULES
  Members and books
    add_book(isbn, title, author, copies=1) -> the normalised ISBN. Adding an ISBN again adds copies (the title must match, or LibraryError).
    add_member(name) -> member id: 1, 2, 3 ... A blank name is a LibraryError.
  Borrowing
    borrow(member_id, isbn) -> Loan, due 14 days after today (self.today()).
    Check in this order: member exists, book exists, member does not already have it, member owes less than 5.00,
    member has fewer than 3 loans, a copy is free FOR THIS MEMBER (see Reservations). Each failure has its own error from errors.py.
  Returning and fines
    return_book(member_id, isbn) -> fine in cents. 25 cents per full day after the due date, never more than 10.00. The fine is added to what the member owes.
    Returning on the due date is not late. Returning a book you do not have is NotBorrowed.
    fines_owed(member_id), pay_fine(member_id, cents) -> what is still owed. Zero, negative, non-integer or too-large payments are a FineError.
  Reservations (a queue for each book, first in line first)
    reserve(member_id, isbn) -> your place in line (1 is first). Refused (NotReservable) if a copy is free for you, or you are already waiting.
    Free copies are HELD for the queue: a member who is in the queue can borrow only if their place is no further than the number of free copies;
    a member who is not in the queue can borrow only if there are MORE free copies than people waiting. Borrowing takes you out of the queue.
    queue_position(member_id, isbn) -> place, or None.
  Renewing
    renew(member_id, isbn) -> the new Loan, due 7 days after the OLD due date. Only once. Not when overdue (today is after the due date). Not when anyone is waiting.
  Looking
    available(isbn) -> free copies. loans_of(member_id) -> loans sorted by due date then isbn.
    search(text) -> books whose title or author contains text (any case), sorted by title then isbn.
    overdue_report(on=None) -> [(member name, title, days overdue)], longest first, then by name, then by title.

HINTS: keep loans in a dict keyed by (member_id, isbn). Compute `available` from the loans, do not keep a second counter that can drift.
       Do the checks BEFORE you change anything, so a refused request leaves no trace.
"""
from datetime import date

from .errors import *  # noqa: F403  (every error you need)
from .isbn import normalize_isbn  # noqa: F401
from .models import Book, Loan, Member  # noqa: F401

LOAN_DAYS = 14
RENEW_DAYS = 7
MAX_LOANS = 3
FINE_PER_DAY_CENTS = 25
FINE_CAP_CENTS = 1000
BLOCK_AT_CENTS = 500


def fine_for(days_late):
    """25 cents for each full day late, never more than 10.00. Zero or negative days late is free."""
    raise NotImplementedError("write fine_for")


class Library:
    def __init__(self, today=date.today):
        self.today = today                # a function that returns today's date. Tests pass a Clock.
        # TODO: your own data structures here

    def add_book(self, isbn, title, author, copies=1):
        raise NotImplementedError

    def add_member(self, name):
        raise NotImplementedError

    def available(self, isbn):
        raise NotImplementedError

    def borrow(self, member_id, isbn):
        raise NotImplementedError

    def return_book(self, member_id, isbn):
        raise NotImplementedError

    def renew(self, member_id, isbn):
        raise NotImplementedError

    def reserve(self, member_id, isbn):
        raise NotImplementedError

    def queue_position(self, member_id, isbn):
        raise NotImplementedError

    def fines_owed(self, member_id):
        raise NotImplementedError

    def pay_fine(self, member_id, cents):
        raise NotImplementedError

    def loans_of(self, member_id):
        raise NotImplementedError

    def search(self, text):
        raise NotImplementedError

    def overdue_report(self, on=None):
        raise NotImplementedError
