"""Worked answers to exercises 2, 3 and 5. Each function takes an open sqlite3 connection."""


def rename_city(conn, old, new):
    """Exercise 2: change every contact in `old` to `new`. Returns how many rows changed."""
    with conn:
        cursor = conn.execute("UPDATE contacts SET city = ? WHERE city = ?", (new, old))
    return cursor.rowcount


def contacts_without_tags(conn):
    """Exercise 3: names of contacts that have no tag. A LEFT JOIN keeps contacts with nothing to join."""
    rows = conn.execute(
        "SELECT c.name FROM contacts c LEFT JOIN tags t ON t.contact_id = c.id "
        "WHERE t.tag IS NULL ORDER BY c.name").fetchall()
    return [row[0] for row in rows]


def swap_cities(conn, first_id, second_id):
    """Exercise 5: two contacts trade cities. Both updates happen or neither does."""
    with conn:
        first = conn.execute("SELECT city FROM contacts WHERE id = ?", (first_id,)).fetchone()
        if first is None:
            raise KeyError(first_id)
        conn.execute("UPDATE contacts SET city = (SELECT city FROM contacts WHERE id = ?) WHERE id = ?",
                     (second_id, first_id))
        second = conn.execute("UPDATE contacts SET city = ? WHERE id = ?", (first[0], second_id))
        if second.rowcount != 1:
            raise KeyError(second_id)                 # the first update is rolled back
