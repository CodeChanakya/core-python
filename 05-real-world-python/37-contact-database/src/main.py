"""Adds, searches, updates, deletes and imports, then reopens a file database."""
import sqlite3
import tempfile
from pathlib import Path

from contacts import ContactBook, DuplicateEmail


def names(contacts):
    return [c["name"] for c in contacts]


def main():
    book = ContactBook()
    print("1. Adding (SQLite numbers each new row)")
    people = [("Alice Johnson", "alice@example.com", "555-0101", "Paris", ["work", "friend"]),
              ("Bob Smith", "bob@example.com", None, "London", ["work"]),
              ("Carla Gómez", "carla@example.com", "555-0103", "Madrid", ["friend"]),
              ("Dan O'Brien", "dan@example.com", "555-0104", "London", []),
              ("Eve Adams", "eve@example.com", None, "Paris", ["family", "friend"])]
    for name, email, phone, city, tags in people:
        print(f"   id {book.add(name, email, phone, city, tags)}: {name}")
    print()

    print("2. The database enforces its rules")
    for label, call in [("same e-mail, other case", lambda: book.add("Bobby", "BOB@example.com")),
                        ("no name", lambda: book.add("  ", "x@example.com")),
                        ("bad e-mail", lambda: book.add("Xavier", "xavier-at-example.com"))]:
        try:
            call()
        except (DuplicateEmail, ValueError) as error:
            print(f"   {label:24}-> {type(error).__name__}: {error}")
    print("   contacts after the refusals:", book.count())
    print()

    print("3. Reading")
    print("   get(1)            :", book.get(1))
    print("   find_by_email     :", book.find_by_email(" ALICE@example.com ")["name"])
    print("   get(99)           :", book.get(99))
    print("   everyone          :", names(book.everyone()))
    print("   in London         :", names(book.in_city("London")))
    print("   tagged 'friend'   :", names(book.with_tag("friend")))
    print("   without a phone   :", book.without_phone())
    print()

    print("4. Searching with awkward text")
    book.add("100% Pure Coffee", "shop_one@example.com", city="Rome")
    for text in ["ali", "O'Br", "%", "_", "x' OR '1'='1"]:
        print(f"   search {text!r:16}->", names(book.search(text)))
    print()

    print("5. Changing and deleting")
    print("   update phone of 2:", book.update_phone(2, "555-0102"), "| of 99:", book.update_phone(99, "000"))
    print("   tags before delete:", book.tag_counts())
    print("   delete 1:", book.delete(1), "| delete 1 again:", book.delete(1))
    print("   tags after  delete:", book.tag_counts(), "(Alice's tags went with her)")
    print()

    print("6. All or nothing")
    before = book.count()
    bad_batch = [{"name": "Fay", "email": "fay@example.com", "tags": ["new"]},
                 {"name": "Gus", "email": "gus@example.com"},
                 {"name": "Copy of Eve", "email": "eve@example.com"},
                 {"name": "Hal", "email": "hal@example.com"}]
    try:
        book.import_many(bad_batch)
    except DuplicateEmail as error:
        print(f"   third row refused ({error}); contacts: {before} before, {book.count()} after")
    good_batch = bad_batch[:2] + bad_batch[3:]
    print("   batch without the bad row imported:", book.import_many(good_batch), "| contacts:", book.count())
    fay = book.find_by_email("fay@example.com")["id"]
    book.merge(5, fay)
    print("   merge Fay into Eve: Eve now has", book.get(5)["tags"], "| Fay is gone:", book.find_by_email("fay@example.com") is None)
    for keep, drop in [(5, 5), (5, 99)]:
        try:
            book.merge(keep, drop)
        except (ValueError, KeyError) as error:
            print(f"   merge({keep}, {drop}) -> {type(error).__name__}: {error}")
    print()

    print("7. Questions in SQL")
    print("   per city:", book.city_counts())
    print("   per tag :", book.tag_counts())
    book.close()
    print()

    print("8. A file database survives a restart")
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "contacts.db"
        with ContactBook(path) as first:
            first.add("Ivy", "ivy@example.com", city="Oslo", tags=["work"])
        with ContactBook(path) as second:
            print("   after reopening:", names(second.everyone()))
        print("   an in-memory book is empty on creation:", ContactBook().count())
    print()

    print("9. Foreign keys must be switched on")
    raw = sqlite3.connect(":memory:")
    raw.executescript("CREATE TABLE a (id INTEGER PRIMARY KEY); CREATE TABLE b (a_id INTEGER REFERENCES a(id));")
    raw.execute("INSERT INTO b VALUES (42)")
    print("   a row pointing at a missing parent was accepted:", raw.execute("SELECT COUNT(*) FROM b").fetchone()[0] == 1)
    raw.commit()                                       # the pragma is ignored while a transaction is open
    raw.execute("PRAGMA foreign_keys = ON")
    try:
        raw.execute("INSERT INTO b VALUES (43)")
    except sqlite3.IntegrityError as error:
        print("   with the pragma on:", type(error).__name__)
    raw.close()


if __name__ == "__main__":
    main()
