"""The reference solution at work. 'Today' is a Clock that the demo moves forward."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from library import InvalidISBN, Library, LibraryError, at, check_digit, normalize_isbn

KR = "978-0-13-110362-7"


def isbn(prefix12):
    return prefix12 + str(check_digit(prefix12))


def main():
    clock = at(2026, 6, 1)
    library = Library(today=clock)

    print("1. ISBN-13 and its check digit")
    print("   check digit of 978013110362 :", check_digit("978013110362"))
    print("   normalised                  :", normalize_isbn(KR))
    for text in ["9780131103628", "97801311036", "978-0-13-11036X-7"]:
        try:
            normalize_isbn(text)
        except InvalidISBN as error:
            print("   refused:", error)
    print()

    print("2. Books and members")
    python_book = library.add_book(isbn("978111111111"), "Learn Python", "A. Writer", copies=2)
    sql_book = library.add_book(isbn("978222222222"), "SQL for Testers", "B. Author")
    c_book = library.add_book(KR, "The C Programming Language", "K and R")
    library.add_book(isbn("978111111111"), "Learn Python", "A. Writer")
    asha, ravi, meera = (library.add_member(name) for name in ("Asha", "Ravi", "Meera"))
    print("   free copies of Learn Python after adding one more:", library.available(python_book))
    print("   search 'python':", [book.title for book in library.search("python")])
    print()

    print("3. Borrowing, and the limits")
    loan = library.borrow(asha, python_book)
    print("   borrowed on", loan.borrowed, "due", loan.due)
    library.borrow(asha, sql_book)
    library.borrow(asha, c_book)
    for label, action in [("a fourth book", lambda: library.borrow(asha, isbn("978111111111"))),
                          ("the same book twice", lambda: library.borrow(ravi, sql_book) or library.borrow(ravi, sql_book)),
                          ("an unknown book", lambda: library.borrow(ravi, isbn("978999999999")))]:
        try:
            action()
        except LibraryError as error:
            print(f"   {label:<22}-> {type(error).__name__}: {error}")
    print()

    print("4. Returning: on time, then late")
    clock.advance(10)
    print("   Asha returns Learn Python on day 10, fine:", library.return_book(asha, python_book))
    clock.advance(10)
    print("   she returns SQL for Testers on day 20 (6 days late), fine:", library.return_book(asha, sql_book))
    clock.advance(30)
    print("   and The C Programming Language on day 50 (36 days late), fine:", library.return_book(asha, c_book), "(the cap)")
    print()

    print("5. Fines block borrowing until they are paid")
    print("   Asha owes:", library.fines_owed(asha), "cents")
    try:
        library.borrow(asha, python_book)
    except LibraryError as error:
        print("   refused:", type(error).__name__)
    print("   she pays 6.00, and still owes", library.pay_fine(asha, 600))
    print("   now she can borrow:", library.borrow(asha, python_book).due)
    library.return_book(asha, python_book)
    print()

    print("6. Reservations: first in line gets the next copy")
    library.borrow(ravi, sql_book)
    print("   Meera reserves SQL for Testers, place:", library.reserve(meera, sql_book))
    print("   Asha reserves it too, place:", library.reserve(asha, sql_book))
    library.return_book(ravi, sql_book)
    try:
        library.borrow(asha, sql_book)
    except LibraryError as error:
        print("   Asha tries to jump the queue ->", type(error).__name__)
    print("   Meera borrows it, her due date:", library.borrow(meera, sql_book).due, "| Asha's place now:", library.queue_position(asha, sql_book))
    print()

    print("7. Renewing")
    loan = library.borrow(ravi, python_book)
    print("   Ravi renews Learn Python: due", loan.due, "->", library.renew(ravi, python_book).due)
    for label, action in [("renew a second time", lambda: library.renew(ravi, python_book)),
                          ("renew a book with a queue", lambda: library.renew(meera, sql_book))]:
        try:
            action()
        except LibraryError as error:
            print(f"   {label:<26}-> {error}")
    print()

    print("8. The overdue report")
    clock.advance(40)
    for name, title, days in library.overdue_report():
        print(f"   {name:<8}{title:<30}{days:>3} days")


if __name__ == "__main__":
    main()
