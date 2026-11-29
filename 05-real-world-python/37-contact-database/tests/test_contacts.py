import sqlite3
import tempfile
import unittest
from pathlib import Path

from contacts import ContactBook, DuplicateEmail


def names(contacts):
    return [c["name"] for c in contacts]


class BookCase(unittest.TestCase):
    def setUp(self):
        self.book = ContactBook()
        self.addCleanup(self.book.close)
        self.book.add("Alice", "alice@x.io", "111", "Paris", ["work", "friend"])
        self.book.add("bob", "bob@x.io", None, "London", ["work"])
        self.book.add("Carla", "carla@x.io", "333", "Paris")


class AddTest(BookCase):
    def test_ids_count_up(self):
        self.assertEqual(self.book.add("Dan", "dan@x.io"), 4)

    def test_fields_are_saved_and_cleaned(self):
        contact = self.book.get(1)
        self.assertEqual((contact["name"], contact["email"], contact["created"]), ("Alice", "alice@x.io", "2026-03-02"))
        self.assertEqual(contact["tags"], ["friend", "work"])
        new_id = self.book.add("  Dee  ", "  DEE@X.IO ", tags=[" Work ", "work", ""])
        self.assertEqual((self.book.get(new_id)["name"], self.book.get(new_id)["email"]), ("Dee", "dee@x.io"))
        self.assertEqual(self.book.get(new_id)["tags"], ["work"])

    def test_duplicate_email_in_any_case(self):
        with self.assertRaises(DuplicateEmail):
            self.book.add("Other", "ALICE@x.io")
        self.assertEqual(self.book.count(), 3)

    def test_validation(self):
        for name, email in [("", "a@b.co"), ("   ", "a@b.co"), (None, "a@b.co"), ("X", "nope"), ("X", ""), ("X", None)]:
            with self.assertRaises(ValueError, msg=(name, email)):
                self.book.add(name, email)
        self.assertEqual(self.book.count(), 3)

    def test_a_refused_add_leaves_no_tags_behind(self):
        with self.assertRaises(DuplicateEmail):
            self.book.add("Other", "alice@x.io", tags=["ghost"])
        self.assertNotIn("ghost", dict(self.book.tag_counts()))

    def test_apostrophes_and_quotes_in_values(self):
        new_id = self.book.add("Dan O'Brien \"DB\"", "dan@x.io")
        self.assertEqual(self.book.get(new_id)["name"], "Dan O'Brien \"DB\"")


class ReadTest(BookCase):
    def test_get_and_missing(self):
        self.assertEqual(self.book.get(2)["name"], "bob")
        self.assertIsNone(self.book.get(99))
        self.assertIsNone(self.book.find_by_email("nobody@x.io"))

    def test_find_by_email_cleans_the_text(self):
        self.assertEqual(self.book.find_by_email("  BOB@X.io ")["id"], 2)

    def test_sorted_ignoring_case(self):
        self.assertEqual(names(self.book.everyone()), ["Alice", "bob", "Carla"])

    def test_city_tag_and_phone_queries(self):
        self.assertEqual(names(self.book.in_city("Paris")), ["Alice", "Carla"])
        self.assertEqual(names(self.book.in_city("Nowhere")), [])
        self.assertEqual(names(self.book.with_tag(" WORK ")), ["Alice", "bob"])
        self.assertEqual(self.book.without_phone(), ["bob"])

    def test_counts(self):
        self.assertEqual(self.book.city_counts(), {"Paris": 2, "London": 1})
        self.assertEqual(self.book.tag_counts(), [("work", 2), ("friend", 1)])

    def test_a_contact_without_a_city_is_not_counted(self):
        self.book.add("Nomad", "n@x.io")
        self.assertEqual(sum(self.book.city_counts().values()), 3)

    def test_search(self):
        self.assertEqual(names(self.book.search("AL")), ["Alice"])
        self.assertEqual(names(self.book.search("x.io")), ["Alice", "bob", "Carla"])
        self.assertEqual(self.book.search("zzz"), [])

    def test_search_treats_symbols_as_plain_text(self):
        self.book.add("100% Pure", "shop_one@x.io")
        self.assertEqual(names(self.book.search("%")), ["100% Pure"])
        self.assertEqual(names(self.book.search("_")), ["100% Pure"])
        self.assertEqual(names(self.book.search("p_r")), [])

    def test_hostile_text_is_just_text(self):
        for evil in ["x' OR '1'='1", "'; DROP TABLE contacts; --", "\" OR 1=1 --"]:
            self.assertEqual(self.book.search(evil), [])
        self.assertEqual(self.book.count(), 3)


class ChangeTest(BookCase):
    def test_update_phone(self):
        self.assertTrue(self.book.update_phone(2, "222"))
        self.assertEqual(self.book.get(2)["phone"], "222")
        self.assertTrue(self.book.update_phone(2, None))
        self.assertIsNone(self.book.get(2)["phone"])
        self.assertFalse(self.book.update_phone(99, "000"))

    def test_delete_removes_tags_too(self):
        self.assertTrue(self.book.delete(1))
        self.assertFalse(self.book.delete(1))
        self.assertEqual(self.book.tag_counts(), [("work", 1)])

    def test_merge(self):
        self.book.merge(3, 1)
        self.assertEqual(self.book.get(3)["tags"], ["friend", "work"])
        self.assertIsNone(self.book.get(1))

    def test_merge_does_not_duplicate_shared_tags(self):
        self.book.merge(2, 1)
        self.assertEqual(self.book.get(2)["tags"], ["friend", "work"])

    def test_merge_refusals_change_nothing(self):
        for keep, drop, error in [(1, 1, ValueError), (1, 99, KeyError), (99, 1, KeyError)]:
            with self.assertRaises(error):
                self.book.merge(keep, drop)
        self.assertEqual(self.book.count(), 3)
        self.assertEqual(self.book.get(1)["tags"], ["friend", "work"])


class TransactionTest(BookCase):
    def test_import_many(self):
        rows = [{"name": "A", "email": "a@x.io"}, {"name": "B", "email": "b@x.io", "tags": ["t"]}]
        self.assertEqual(self.book.import_many(rows), 2)
        self.assertEqual(self.book.count(), 5)

    def test_one_bad_row_cancels_the_whole_batch(self):
        rows = [{"name": "A", "email": "a@x.io", "tags": ["t"]}, {"name": "B", "email": "b@x.io"},
                {"name": "Dup", "email": "alice@x.io"}, {"name": "C", "email": "c@x.io"}]
        with self.assertRaises(DuplicateEmail):
            self.book.import_many(rows)
        self.assertEqual(self.book.count(), 3)
        self.assertIsNone(self.book.find_by_email("a@x.io"))
        self.assertNotIn("t", dict(self.book.tag_counts()))

    def test_a_validation_error_also_cancels_the_batch(self):
        with self.assertRaises(ValueError):
            self.book.import_many([{"name": "A", "email": "a@x.io"}, {"name": "", "email": "b@x.io"}])
        self.assertEqual(self.book.count(), 3)

    def test_the_book_works_after_a_rollback(self):
        with self.assertRaises(DuplicateEmail):
            self.book.import_many([{"name": "A", "email": "a@x.io"}, {"name": "B", "email": "alice@x.io"}])
        self.book.add("Fine", "fine@x.io")
        self.assertEqual(self.book.count(), 4)

    def test_empty_import(self):
        self.assertEqual(self.book.import_many([]), 0)


class StorageTest(unittest.TestCase):
    def test_a_file_database_is_kept_between_connections(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "c.db"
            with ContactBook(path) as first:
                first.add("Ivy", "ivy@x.io", tags=["work"])
            with ContactBook(path) as second:
                self.assertEqual(names(second.everyone()), ["Ivy"])
                self.assertEqual(second.get(1)["tags"], ["work"])

    def test_memory_databases_are_separate(self):
        a, b = ContactBook(), ContactBook()
        self.addCleanup(a.close)
        self.addCleanup(b.close)
        a.add("Solo", "solo@x.io")
        self.assertEqual(b.count(), 0)

    def test_closed_book_cannot_be_used(self):
        book = ContactBook()
        book.close()
        with self.assertRaises(sqlite3.ProgrammingError):
            book.count()

    def test_with_closes_the_book(self):
        with ContactBook() as book:
            pass
        with self.assertRaises(sqlite3.ProgrammingError):
            book.count()

    def test_with_on_a_raw_connection_does_not_close_it(self):
        conn = sqlite3.connect(":memory:")
        self.addCleanup(conn.close)
        with conn:
            conn.execute("CREATE TABLE t (x)")
        self.assertEqual(conn.execute("SELECT COUNT(*) FROM t").fetchone()[0], 0)

    def test_foreign_keys_are_off_unless_asked(self):
        conn = sqlite3.connect(":memory:")
        self.addCleanup(conn.close)
        conn.executescript("CREATE TABLE a (id INTEGER PRIMARY KEY); CREATE TABLE b (a_id INTEGER REFERENCES a(id));")
        conn.execute("INSERT INTO b VALUES (42)")
        conn.commit()                                  # the pragma is ignored while a transaction is open
        conn.execute("PRAGMA foreign_keys = ON")
        with self.assertRaises(sqlite3.IntegrityError):
            conn.execute("INSERT INTO b VALUES (43)")

    def test_book_turns_foreign_keys_on(self):
        with ContactBook() as book:
            with self.assertRaises(sqlite3.IntegrityError):
                book.conn.execute("INSERT INTO tags (contact_id, tag) VALUES (99, 'x')")


if __name__ == "__main__":
    unittest.main()
