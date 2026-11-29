"""A contact book stored in SQLite."""
import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS contacts (
    id      INTEGER PRIMARY KEY,          -- SQLite numbers new rows for us: 1, 2, 3 ...
    name    TEXT NOT NULL,
    email   TEXT NOT NULL UNIQUE,         -- the database itself refuses a second row with this e-mail
    phone   TEXT,                         -- may be empty (NULL)
    city    TEXT,
    created TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS tags (
    contact_id INTEGER NOT NULL REFERENCES contacts(id) ON DELETE CASCADE,
    tag        TEXT NOT NULL,
    PRIMARY KEY (contact_id, tag)         -- the same tag cannot be added twice to one contact
);
"""


class DuplicateEmail(Exception):
    """Raised when an e-mail address is already in the book."""


class ContactBook:
    def __init__(self, path=":memory:", today="2026-03-02"):
        """path=':memory:' is a database that lives only as long as the connection. `today` is passed in."""
        self.today = today
        self.conn = sqlite3.connect(path)
        self.conn.row_factory = sqlite3.Row           # rows can be read by column name
        self.conn.execute("PRAGMA foreign_keys = ON")  # SQLite ignores foreign keys unless asked
        self.conn.executescript(SCHEMA)

    def close(self):
        self.conn.close()

    def __enter__(self):
        return self

    def __exit__(self, error_type, error, traceback):
        self.close()                                  # note: `with conn:` alone does NOT close a connection
        return False

    # ---- writing ----------------------------------------------------------------------------

    def _insert(self, name, email, phone, city, tags):
        """One contact and its tags. It does not commit: the caller decides what belongs together."""
        name = (name or "").strip()
        email = (email or "").strip().lower()
        if not name:
            raise ValueError("name is required")
        if "@" not in email:
            raise ValueError(f"email {email!r} is not valid")
        try:
            cursor = self.conn.execute(
                "INSERT INTO contacts (name, email, phone, city, created) VALUES (?, ?, ?, ?, ?)",
                (name, email, phone, city, self.today))
        except sqlite3.IntegrityError as error:
            if "UNIQUE" in str(error):
                raise DuplicateEmail(email) from None
            raise
        contact_id = cursor.lastrowid
        for tag in sorted({t.strip().lower() for t in tags if t.strip()}):
            self.conn.execute("INSERT INTO tags (contact_id, tag) VALUES (?, ?)", (contact_id, tag))
        return contact_id

    def add(self, name, email, phone=None, city=None, tags=()):
        with self.conn:                               # commit if the block works, roll back if it raises
            return self._insert(name, email, phone, city, tags)

    def import_many(self, rows):
        """All or nothing: if any row fails, none of the rows are saved."""
        with self.conn:
            for row in rows:
                self._insert(row.get("name"), row.get("email"), row.get("phone"),
                             row.get("city"), row.get("tags", ()))
        return len(rows)

    def update_phone(self, contact_id, phone):
        with self.conn:
            cursor = self.conn.execute("UPDATE contacts SET phone = ? WHERE id = ?", (phone, contact_id))
        return cursor.rowcount == 1                   # rowcount: how many rows the statement changed

    def delete(self, contact_id):
        with self.conn:
            cursor = self.conn.execute("DELETE FROM contacts WHERE id = ?", (contact_id,))
        return cursor.rowcount == 1

    def merge(self, keep_id, drop_id):
        """Move the tags of one contact onto another, then delete the first. Both steps or neither."""
        if keep_id == drop_id:
            raise ValueError("cannot merge a contact with itself")
        with self.conn:
            for contact_id in (keep_id, drop_id):
                if self.conn.execute("SELECT 1 FROM contacts WHERE id = ?", (contact_id,)).fetchone() is None:
                    raise KeyError(contact_id)
            self.conn.execute(
                "INSERT OR IGNORE INTO tags (contact_id, tag) SELECT ?, tag FROM tags WHERE contact_id = ?",
                (keep_id, drop_id))
            self.conn.execute("DELETE FROM contacts WHERE id = ?", (drop_id,))

    # ---- reading ----------------------------------------------------------------------------

    def _with_tags(self, row):
        if row is None:
            return None
        contact = dict(row)
        contact["tags"] = [r["tag"] for r in self.conn.execute(
            "SELECT tag FROM tags WHERE contact_id = ? ORDER BY tag", (row["id"],))]
        return contact

    def get(self, contact_id):
        row = self.conn.execute("SELECT * FROM contacts WHERE id = ?", (contact_id,)).fetchone()
        return self._with_tags(row)

    def find_by_email(self, email):
        row = self.conn.execute("SELECT * FROM contacts WHERE email = ?", (email.strip().lower(),)).fetchone()
        return self._with_tags(row)

    def everyone(self):
        rows = self.conn.execute("SELECT * FROM contacts ORDER BY name COLLATE NOCASE, id").fetchall()
        return [self._with_tags(row) for row in rows]

    def in_city(self, city):
        rows = self.conn.execute(
            "SELECT * FROM contacts WHERE city = ? ORDER BY name COLLATE NOCASE, id", (city,)).fetchall()
        return [self._with_tags(row) for row in rows]

    def with_tag(self, tag):
        rows = self.conn.execute(
            "SELECT c.* FROM contacts c JOIN tags t ON t.contact_id = c.id "
            "WHERE t.tag = ? ORDER BY c.name COLLATE NOCASE, c.id", (tag.strip().lower(),)).fetchall()
        return [self._with_tags(row) for row in rows]

    def search(self, text):
        """Contacts whose name or e-mail contains the text. % and _ in the text mean themselves."""
        pattern = "%" + text.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_") + "%"
        rows = self.conn.execute(
            "SELECT * FROM contacts WHERE name LIKE ? ESCAPE '\\' OR email LIKE ? ESCAPE '\\' "
            "ORDER BY name COLLATE NOCASE, id", (pattern, pattern)).fetchall()
        return [self._with_tags(row) for row in rows]

    def count(self):
        return self.conn.execute("SELECT COUNT(*) FROM contacts").fetchone()[0]

    def city_counts(self):
        rows = self.conn.execute(
            "SELECT city, COUNT(*) AS n FROM contacts WHERE city IS NOT NULL "
            "GROUP BY city ORDER BY n DESC, city").fetchall()
        return {row["city"]: row["n"] for row in rows}

    def tag_counts(self):
        rows = self.conn.execute(
            "SELECT tag, COUNT(*) AS n FROM tags GROUP BY tag ORDER BY n DESC, tag").fetchall()
        return [(row["tag"], row["n"]) for row in rows]

    def without_phone(self):
        rows = self.conn.execute(
            "SELECT name FROM contacts WHERE phone IS NULL ORDER BY name COLLATE NOCASE").fetchall()
        return [row["name"] for row in rows]
