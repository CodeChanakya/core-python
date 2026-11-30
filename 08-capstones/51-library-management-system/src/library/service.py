"""The Library. Every rule of the specification is a line in here."""
from dataclasses import replace
from datetime import date

from .errors import (AlreadyBorrowed, BorrowingBlocked, FineError, LibraryError, LimitReached, NoCopyAvailable, NotBorrowed,
                     NotReservable, RenewNotAllowed, UnknownBook, UnknownMember)
from .isbn import normalize_isbn
from .models import Book, Loan, Member

LOAN_DAYS = 14
RENEW_DAYS = 7
MAX_LOANS = 3
FINE_PER_DAY_CENTS = 25
FINE_CAP_CENTS = 1000
BLOCK_AT_CENTS = 500


def fine_for(days_late):
    """25 cents for each full day late, never more than 10.00. On time (or 0 days late) is free."""
    return min(max(days_late, 0) * FINE_PER_DAY_CENTS, FINE_CAP_CENTS)


class Library:
    def __init__(self, today=date.today):
        self.today = today
        self._books = {}
        self._members = {}
        self._loans = {}                  # (member_id, isbn) -> Loan
        self._queues = {}                 # isbn -> [member ids, first in line first]
        self._next_member = 1

    # ---- helpers ---------------------------------------------------------------------------------
    def _book(self, isbn):
        key = normalize_isbn(isbn)
        if key not in self._books:
            raise UnknownBook(f"no book with ISBN {key}")
        return self._books[key]

    def _member(self, member_id):
        if member_id not in self._members:
            raise UnknownMember(f"no member {member_id}")
        return self._members[member_id]

    def _out(self, isbn):
        return sum(1 for (_, loan_isbn) in self._loans if loan_isbn == isbn)

    def available(self, isbn):
        book = self._book(isbn)
        return book.copies - self._out(book.isbn)

    def _can_take(self, member_id, isbn):
        """Free copies are held for the queue: a queued member needs to be among the first `free` in line; others need more free copies than people waiting."""
        free, queue = self.available(isbn), self._queues.get(isbn, [])
        if member_id in queue:
            return queue.index(member_id) < free
        return free > len(queue)

    # ---- setting up ------------------------------------------------------------------------------
    def add_book(self, isbn, title, author, copies=1):
        key = normalize_isbn(isbn)
        if isinstance(copies, bool) or not isinstance(copies, int) or copies < 1:
            raise LibraryError("copies must be a whole number of at least 1")
        if not title.strip() or not author.strip():
            raise LibraryError("a book needs a title and an author")
        if key in self._books:
            if self._books[key].title != title.strip():
                raise LibraryError(f"ISBN {key} is already registered as {self._books[key].title!r}")
            self._books[key].copies += copies
        else:
            self._books[key] = Book(key, title.strip(), author.strip(), copies)
        return key

    def add_member(self, name):
        if not isinstance(name, str) or not name.strip():
            raise LibraryError("a member needs a name")
        member = Member(self._next_member, name.strip())
        self._members[member.id] = member
        self._next_member += 1
        return member.id

    # ---- lending ---------------------------------------------------------------------------------
    def borrow(self, member_id, isbn):
        member, book = self._member(member_id), self._book(isbn)
        if (member_id, book.isbn) in self._loans:
            raise AlreadyBorrowed(f"{member.name} already has {book.title!r}")
        if member.fines_cents >= BLOCK_AT_CENTS:
            raise BorrowingBlocked(f"{member.name} owes {member.fines_cents} cents")
        if len(self.loans_of(member_id)) >= MAX_LOANS:
            raise LimitReached(f"{member.name} already has {MAX_LOANS} books")
        if not self._can_take(member_id, book.isbn):
            raise NoCopyAvailable(f"no copy of {book.title!r} is free for {member.name}")
        queue = self._queues.get(book.isbn, [])
        if member_id in queue:
            queue.remove(member_id)
        loan = Loan(member_id, book.isbn, self.today(), self.today().__class__.fromordinal(self.today().toordinal() + LOAN_DAYS))
        self._loans[(member_id, book.isbn)] = loan
        return loan

    def return_book(self, member_id, isbn):
        """Take a book back. Returns the fine in cents (0 if it was on time) and adds it to what the member owes."""
        member, book = self._member(member_id), self._book(isbn)
        loan = self._loans.pop((member_id, book.isbn), None)
        if loan is None:
            raise NotBorrowed(f"{member.name} does not have {book.title!r}")
        fine = fine_for((self.today() - loan.due).days)
        member.fines_cents += fine
        return fine

    def renew(self, member_id, isbn):
        member, book = self._member(member_id), self._book(isbn)
        loan = self._loans.get((member_id, book.isbn))
        if loan is None:
            raise NotBorrowed(f"{member.name} does not have {book.title!r}")
        if loan.renewals >= 1:
            raise RenewNotAllowed("a loan can be renewed only once")
        if self.today() > loan.due:
            raise RenewNotAllowed("an overdue loan cannot be renewed")
        if self._queues.get(book.isbn):
            raise RenewNotAllowed("someone is waiting for this book")
        renewed = replace(loan, due=loan.due.__class__.fromordinal(loan.due.toordinal() + RENEW_DAYS), renewals=loan.renewals + 1)
        self._loans[(member_id, book.isbn)] = renewed
        return renewed

    # ---- reservations ----------------------------------------------------------------------------
    def reserve(self, member_id, isbn):
        """Join the queue for a book. Returns your place in line (1 is first)."""
        member, book = self._member(member_id), self._book(isbn)
        if (member_id, book.isbn) in self._loans:
            raise AlreadyBorrowed(f"{member.name} already has {book.title!r}")
        queue = self._queues.setdefault(book.isbn, [])
        if member_id in queue:
            raise NotReservable(f"{member.name} is already waiting for {book.title!r}")
        if self._can_take(member_id, book.isbn):
            raise NotReservable("a copy is free: borrow it instead")
        queue.append(member_id)
        return len(queue)

    def queue_position(self, member_id, isbn):
        """1 for first in line, or None if the member is not waiting."""
        queue = self._queues.get(self._book(isbn).isbn, [])
        return queue.index(member_id) + 1 if member_id in queue else None

    # ---- fines -----------------------------------------------------------------------------------
    def fines_owed(self, member_id):
        return self._member(member_id).fines_cents

    def pay_fine(self, member_id, cents):
        """Pay some or all of the fines. Returns what is still owed."""
        member = self._member(member_id)
        if isinstance(cents, bool) or not isinstance(cents, int) or cents < 1:
            raise FineError("a payment is a whole number of cents above zero")
        if cents > member.fines_cents:
            raise FineError(f"{member.name} owes only {member.fines_cents} cents")
        member.fines_cents -= cents
        return member.fines_cents

    # ---- looking ---------------------------------------------------------------------------------
    def loans_of(self, member_id):
        self._member(member_id)
        return sorted((loan for (owner, _), loan in self._loans.items() if owner == member_id), key=lambda loan: (loan.due, loan.isbn))

    def search(self, text):
        """Books whose title or author contains `text`, any case, sorted by title then ISBN."""
        needle = text.strip().lower()
        found = [book for book in self._books.values() if needle in book.title.lower() or needle in book.author.lower()]
        return sorted(found, key=lambda book: (book.title.lower(), book.isbn))

    def overdue_report(self, on=None):
        """[(member name, book title, days overdue)], the longest overdue first, then by name."""
        today = on or self.today()
        rows = []
        for loan in self._loans.values():
            days = (today - loan.due).days
            if days > 0:
                rows.append((self._members[loan.member_id].name, self._books[loan.isbn].title, days))
        return sorted(rows, key=lambda row: (-row[2], row[0], row[1]))
