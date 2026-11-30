"""The Bank. Every operation that changes anything is ONE transaction: all of it happens, or none of it."""
from dataclasses import dataclass

from .errors import AccountClosed, AccountNotFound, BankError, InsufficientFunds, SameAccount
from .money import check_cents, format_cents


@dataclass(frozen=True)
class Entry:
    """One line of an account's history."""
    kind: str
    delta_cents: int
    balance_after: int
    counterpart_id: int | None
    note: str


class Bank:
    def __init__(self, conn):
        self.conn = conn

    # ---- reading ---------------------------------------------------------------------------------
    def _account(self, account_id):
        row = self.conn.execute("SELECT id, owner, balance_cents, status FROM accounts WHERE id = ?", (account_id,)).fetchone()
        if row is None:
            raise AccountNotFound(account_id)
        return row

    def _open_account(self, account_id):
        row = self._account(account_id)
        if row["status"] != "open":
            raise AccountClosed(account_id)
        return row

    def balance(self, account_id):
        return self._account(account_id)["balance_cents"]

    def owner(self, account_id):
        return self._account(account_id)["owner"]

    def is_open(self, account_id):
        return self._account(account_id)["status"] == "open"

    def history(self, account_id):
        self._account(account_id)
        rows = self.conn.execute(
            "SELECT kind, delta_cents, balance_after, counterpart_id, note FROM ledger WHERE account_id = ? ORDER BY id",
            (account_id,))
        return [Entry(**dict(row)) for row in rows]

    def total_held(self):
        """All the money in all the accounts, in cents."""
        return self.conn.execute("SELECT COALESCE(SUM(balance_cents), 0) FROM accounts").fetchone()[0]

    def statement(self, account_id):
        lines = [f"Statement for account {account_id}, owner {self.owner(account_id)}"]
        for entry in self.history(account_id):
            other = f" (with {entry.counterpart_id})" if entry.counterpart_id else ""
            lines.append(f"  {entry.kind:<12}{format_cents(entry.delta_cents):>12}{format_cents(entry.balance_after):>12}{other}")
        lines.append(f"  balance: {format_cents(self.balance(account_id))}")
        return "\n".join(lines)

    # ---- changing --------------------------------------------------------------------------------
    def _record(self, account_id, kind, delta, counterpart=None, note=""):
        """Add one ledger line. It reads the balance as it is NOW, inside the current transaction."""
        balance = self.conn.execute("SELECT balance_cents FROM accounts WHERE id = ?", (account_id,)).fetchone()[0]
        self.conn.execute(
            "INSERT INTO ledger (account_id, kind, delta_cents, balance_after, counterpart_id, note) VALUES (?, ?, ?, ?, ?, ?)",
            (account_id, kind, delta, balance, counterpart, note))
        return balance

    def open_account(self, owner, opening_cents=0):
        if not isinstance(owner, str) or not owner.strip():
            raise BankError("an account needs an owner name")
        if opening_cents:
            check_cents(opening_cents)
        with self.conn:                               # commit if the block ends normally, roll back if it raises
            cursor = self.conn.execute("INSERT INTO accounts (owner, balance_cents) VALUES (?, ?)", (owner.strip(), opening_cents))
            account_id = cursor.lastrowid
            self._record(account_id, "open", opening_cents)
        return account_id

    def deposit(self, account_id, cents, note=""):
        check_cents(cents)
        with self.conn:
            self._open_account(account_id)
            self.conn.execute("UPDATE accounts SET balance_cents = balance_cents + ? WHERE id = ?", (cents, account_id))
            return self._record(account_id, "deposit", cents, note=note)

    def withdraw(self, account_id, cents, note=""):
        check_cents(cents)
        with self.conn:
            account = self._open_account(account_id)
            self._take(account_id, cents, account["balance_cents"])
            return self._record(account_id, "withdraw", -cents, note=note)

    def charge_fee(self, account_id, cents, note="fee"):
        """Like a withdrawal, but recorded as a fee."""
        check_cents(cents)
        with self.conn:
            account = self._open_account(account_id)
            self._take(account_id, cents, account["balance_cents"])
            return self._record(account_id, "fee", -cents, note=note)

    def _take(self, account_id, cents, seen_balance):
        """Remove money only if it is there. The check and the change are ONE statement, so nothing can slip in between."""
        cursor = self.conn.execute(
            "UPDATE accounts SET balance_cents = balance_cents - ? WHERE id = ? AND balance_cents >= ?",
            (cents, account_id, cents))
        if cursor.rowcount != 1:
            raise InsufficientFunds(account_id, seen_balance, cents)

    def transfer(self, source_id, target_id, cents, note=""):
        """Move money between two accounts. Returns (new source balance, new target balance)."""
        check_cents(cents)
        if source_id == target_id:
            raise SameAccount("cannot transfer to the same account")
        with self.conn:
            source = self._open_account(source_id)
            self._open_account(target_id)
            self._take(source_id, cents, source["balance_cents"])
            out = self._record(source_id, "transfer_out", -cents, counterpart=target_id, note=note)
            self.conn.execute("UPDATE accounts SET balance_cents = balance_cents + ? WHERE id = ?", (cents, target_id))
            incoming = self._record(target_id, "transfer_in", cents, counterpart=source_id, note=note)
        return out, incoming

    def close_account(self, account_id):
        with self.conn:
            account = self._open_account(account_id)
            if account["balance_cents"] != 0:
                raise BankError(f"account {account_id} still holds {format_cents(account['balance_cents'])}: withdraw or transfer it first")
            self.conn.execute("UPDATE accounts SET status = 'closed' WHERE id = ?", (account_id,))
            self._record(account_id, "close", 0)

    # ---- checking --------------------------------------------------------------------------------
    def audit(self):
        """Re-add the whole ledger and compare it with the balances. Returns a list of problems: [] means the books balance."""
        problems = []
        sums = self.conn.execute(
            "SELECT a.id, a.balance_cents, COALESCE(SUM(l.delta_cents), 0) AS total, COUNT(l.id) AS lines "
            "FROM accounts a LEFT JOIN ledger l ON l.account_id = a.id GROUP BY a.id ORDER BY a.id")
        for row in sums:
            if row["total"] != row["balance_cents"]:
                problems.append(f"account {row['id']}: balance {row['balance_cents']} but the ledger adds up to {row['total']}")
            if row["lines"] == 0:
                problems.append(f"account {row['id']}: has no ledger lines")
        last = self.conn.execute(
            "SELECT a.id, a.balance_cents, l.balance_after FROM accounts a JOIN ledger l ON l.id = "
            "(SELECT MAX(id) FROM ledger WHERE account_id = a.id) WHERE l.balance_after != a.balance_cents")
        for row in last:
            problems.append(f"account {row['id']}: last ledger line says {row['balance_after']}, balance is {row['balance_cents']}")
        moved = self.conn.execute(
            "SELECT COALESCE(SUM(delta_cents), 0) FROM ledger WHERE kind IN ('transfer_out', 'transfer_in')").fetchone()[0]
        if moved != 0:
            problems.append(f"transfers do not cancel out: they add up to {moved}")
        return problems
