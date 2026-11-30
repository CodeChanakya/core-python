"""The database: two tables, and rules the database itself enforces."""
import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS accounts (
    id            INTEGER PRIMARY KEY,
    owner         TEXT    NOT NULL CHECK (length(trim(owner)) > 0),
    balance_cents INTEGER NOT NULL DEFAULT 0 CHECK (balance_cents >= 0),
    status        TEXT    NOT NULL DEFAULT 'open' CHECK (status IN ('open', 'closed'))
);
CREATE TABLE IF NOT EXISTS ledger (
    id             INTEGER PRIMARY KEY,
    account_id     INTEGER NOT NULL REFERENCES accounts (id),
    kind           TEXT    NOT NULL CHECK (kind IN ('open', 'deposit', 'withdraw', 'transfer_out', 'transfer_in', 'fee', 'close')),
    delta_cents    INTEGER NOT NULL,
    balance_after  INTEGER NOT NULL CHECK (balance_after >= 0),
    counterpart_id INTEGER REFERENCES accounts (id),
    note           TEXT    NOT NULL DEFAULT ''
);
CREATE INDEX IF NOT EXISTS ledger_by_account ON ledger (account_id, id);
"""


def connect(path=":memory:"):
    """Open (and if needed create) a bank database. Rows can be read by column name."""
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")      # SQLite ignores foreign keys unless you ask, once per connection
    conn.executescript(SCHEMA)
    return conn
