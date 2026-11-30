import sqlite3

conn = sqlite3.connect(":memory:", isolation_level=None)          # None = autocommit: every statement is its own transaction
conn.execute("CREATE TABLE accounts (id INTEGER PRIMARY KEY, balance_cents INTEGER NOT NULL)")
conn.executemany("INSERT INTO accounts VALUES (?, ?)", [(1, 10_000), (2, 0)])


def transfer(cents, crash):
    conn.execute("UPDATE accounts SET balance_cents = balance_cents - ? WHERE id = 1", (cents,))
    if crash:
        raise RuntimeError("power cut")
    conn.execute("UPDATE accounts SET balance_cents = balance_cents + ? WHERE id = 2", (cents,))


def total():
    return conn.execute("SELECT SUM(balance_cents) FROM accounts").fetchone()[0]


print("money in the bank before:", total())
try:
    transfer(4_000, crash=True)
except RuntimeError as error:
    print("the transfer failed     :", error)
print("money in the bank after :", total(), "<- 40.00 has vanished")
