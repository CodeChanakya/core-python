import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE users (name TEXT, secret TEXT)")
conn.execute("INSERT INTO users VALUES ('alice', 'a-secret'), ('bob', 'b-secret')")

wanted = "nobody' OR '1'='1"

unsafe = conn.execute(f"SELECT name, secret FROM users WHERE name = '{wanted}'").fetchall()
print("string building :", unsafe)

safe = conn.execute("SELECT name, secret FROM users WHERE name = ?", (wanted,)).fetchall()
print("with a ? marker :", safe)
