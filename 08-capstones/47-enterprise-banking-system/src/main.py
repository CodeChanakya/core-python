"""Eight demos of the bank. Everything printed is the same on every run."""
import sqlite3
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from bank import Bank, BankError, InsufficientFunds, connect, format_cents, parse_amount


def main():
    bank = Bank(connect())
    print("1. Money is cents, and text is parsed without a float")
    for text in ["12.50", "7", "1,234.5", "0.05", "12.345", "-3", "abc"]:
        try:
            print(f"   parse_amount({text!r:10}) = {parse_amount(text)}")
        except BankError as error:
            print(f"   parse_amount({text!r:10}) refused: {error}")
    print("   format_cents(123456789) =", format_cents(123456789))
    print()

    print("2. Open accounts, deposit, withdraw")
    asha = bank.open_account("Asha", parse_amount("100"))
    ravi = bank.open_account("Ravi")
    print("   Asha's account:", asha, "| Ravi's account:", ravi)
    print("   deposit 25.50 into Asha's:", format_cents(bank.deposit(asha, parse_amount("25.50"))))
    print("   withdraw 10.00 from Asha's:", format_cents(bank.withdraw(asha, parse_amount("10"))))
    print()

    print("3. A transfer")
    out, incoming = bank.transfer(asha, ravi, parse_amount("40"), note="rent share")
    print("   Asha now has", format_cents(out), "and Ravi has", format_cents(incoming))
    print("   money in the bank:", format_cents(bank.total_held()))
    print()

    print("4. Things that must fail, and what is left behind")
    for label, action in [("overdraw Ravi by 1.00", lambda: bank.withdraw(ravi, parse_amount("41"))),
                          ("transfer to account 99", lambda: bank.transfer(asha, 99, parse_amount("1"))),
                          ("transfer to yourself", lambda: bank.transfer(asha, asha, parse_amount("1")))]:
        try:
            action()
        except BankError as error:
            print(f"   {label:<24}-> {type(error).__name__}: {error}")
    print("   balances unchanged:", format_cents(bank.balance(asha)), format_cents(bank.balance(ravi)))
    print()

    print("5. A transfer that dies halfway is undone completely")
    bank.conn.execute("CREATE TRIGGER explode BEFORE INSERT ON ledger WHEN NEW.note = 'explode' "
                      "AND NEW.kind = 'transfer_in' BEGIN SELECT RAISE(ABORT, 'disk full'); END")
    before = (bank.balance(asha), bank.balance(ravi), len(bank.history(asha)))
    try:
        bank.transfer(asha, ravi, parse_amount("10"), note="explode")
    except sqlite3.DatabaseError as error:
        print("   the second half failed:", error)
    after = (bank.balance(asha), bank.balance(ravi), len(bank.history(asha)))
    print("   Asha's balance, Ravi's balance and Asha's history length are the same as before:", before == after)
    bank.conn.execute("DROP TRIGGER explode")
    print()

    print("6. The audit re-adds the whole ledger")
    print("   problems found:", bank.audit())
    bank.conn.execute("UPDATE accounts SET balance_cents = balance_cents + 500 WHERE id = ?", (ravi,))
    bank.conn.commit()
    print("   after someone edits a balance by hand:")
    for problem in bank.audit():
        print("    -", problem)
    bank.conn.execute("UPDATE accounts SET balance_cents = balance_cents - 500 WHERE id = ?", (ravi,))
    bank.conn.commit()
    print()

    print("7. A statement, and text that tries to inject SQL")
    print(bank.statement(ravi))
    evil = bank.open_account("Robert'); DROP TABLE accounts;--")
    print("   the owner is stored as plain text:", bank.owner(evil))
    print("   the accounts table is still there:", bank.conn.execute("SELECT COUNT(*) FROM accounts").fetchone()[0], "accounts")
    print()

    print("8. A file database survives a restart")
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "bank.db"
        first = connect(path)
        account = Bank(first).open_account("Meera", parse_amount("250"))
        first.close()
        second = Bank(connect(path))
        print("   after reopening, Meera has:", format_cents(second.balance(account)))
        print("   audit:", second.audit())
        second.conn.close()
    try:
        bank.withdraw(asha, 10**9)
    except InsufficientFunds as error:
        print("   (error details: wanted", error.wanted, "cents)")


if __name__ == "__main__":
    main()
