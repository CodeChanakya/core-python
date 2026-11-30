"""Every error the library raises on purpose. They all share LibraryError."""


class LibraryError(Exception):
    """Base class of every library error."""


class InvalidISBN(LibraryError):
    """Not a valid ISBN-13."""


class UnknownBook(LibraryError):
    pass


class UnknownMember(LibraryError):
    pass


class NoCopyAvailable(LibraryError):
    """Every copy is out (or held for people in the reservation queue)."""


class LimitReached(LibraryError):
    """The member already has the maximum number of books."""


class BorrowingBlocked(LibraryError):
    """The member owes too much in fines."""


class AlreadyBorrowed(LibraryError):
    """The member already has this book."""


class NotBorrowed(LibraryError):
    """The member does not have this book."""


class RenewNotAllowed(LibraryError):
    """Renewed already, overdue, or someone is waiting for the book."""


class NotReservable(LibraryError):
    """A reservation that makes no sense (copies are free, or the member is already waiting)."""


class FineError(LibraryError):
    """A payment that is not a positive whole number of cents, or more than is owed."""
