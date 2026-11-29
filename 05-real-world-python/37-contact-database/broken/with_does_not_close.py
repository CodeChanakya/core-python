import sqlite3

conn = sqlite3.connect(":memory:")
with conn:
    conn.execute("CREATE TABLE t (x)")
    conn.execute("INSERT INTO t VALUES (1)")

print("after the with block, the connection still works:", conn.execute("SELECT x FROM t").fetchone()[0])
conn.close()
try:
    conn.execute("SELECT x FROM t")
except sqlite3.ProgrammingError as error:
    print("after close():", type(error).__name__)
