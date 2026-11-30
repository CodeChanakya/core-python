import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE accounts (id INTEGER PRIMARY KEY, owner TEXT, balance_cents INTEGER)")
conn.executemany("INSERT INTO accounts (owner, balance_cents) VALUES (?, ?)", [("Asha", 500), ("Ravi", 900), ("Meera", 12000)])

owner = "nobody' OR '1'='1"                      # what an attacker types into the "owner" box

unsafe = conn.execute(f"SELECT owner FROM accounts WHERE owner = '{owner}'").fetchall()
safe = conn.execute("SELECT owner FROM accounts WHERE owner = ?", (owner,)).fetchall()

print("built with an f-string :", [row[0] for row in unsafe], "<- every account leaked")
print("built with a ? mark    :", [row[0] for row in safe], "<- the text is only ever data")
