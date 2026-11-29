import sqlite3
import unittest

from solution import contacts_without_tags, rename_city, swap_cities


def make():
    conn = sqlite3.connect(":memory:")
    conn.executescript("""
        CREATE TABLE contacts (id INTEGER PRIMARY KEY, name TEXT, city TEXT);
        CREATE TABLE tags (contact_id INTEGER, tag TEXT);
        INSERT INTO contacts VALUES (1, 'Ann', 'Paris'), (2, 'Bob', 'London'), (3, 'Cy', 'Paris');
        INSERT INTO tags VALUES (1, 'work'), (1, 'friend');
    """)
    return conn


class SolutionTest(unittest.TestCase):
    def setUp(self):
        self.conn = make()
        self.addCleanup(self.conn.close)

    def cities(self):
        return dict(self.conn.execute("SELECT id, city FROM contacts"))

    def test_rename_city(self):
        self.assertEqual(rename_city(self.conn, "Paris", "Lyon"), 2)
        self.assertEqual(self.cities(), {1: "Lyon", 2: "London", 3: "Lyon"})

    def test_rename_nothing(self):
        self.assertEqual(rename_city(self.conn, "Rome", "Milan"), 0)

    def test_without_tags(self):
        self.assertEqual(contacts_without_tags(self.conn), ["Bob", "Cy"])
        self.conn.execute("INSERT INTO tags VALUES (2, 'x')")
        self.assertEqual(contacts_without_tags(self.conn), ["Cy"])

    def test_swap(self):
        swap_cities(self.conn, 1, 2)
        self.assertEqual(self.cities(), {1: "London", 2: "Paris", 3: "Paris"})

    def test_swap_with_a_missing_contact_changes_nothing(self):
        with self.assertRaises(KeyError):
            swap_cities(self.conn, 1, 99)
        self.assertEqual(self.cities(), {1: "Paris", 2: "London", 3: "Paris"})


if __name__ == "__main__":
    unittest.main()
