"""Opens three accounts and runs a day of transactions."""
from account import BankAccount, InsufficientFundsError


def main():
    asha = BankAccount("Asha", 1000)
    bilal = BankAccount("Bilal", 250, minimum=100)
    chitra = BankAccount.from_text("Chitra:75.5")

    print("print(account):", asha)
    print("repr(account) :", repr(bilal))
    print("In a list     :", [asha, chitra])
    print("Bank name     :", asha.bank_name, "| same for all:", asha.bank_name is bilal.bank_name)
    print("Accounts opened:", BankAccount.accounts_opened)
    print()

    print("deposit 500   ->", asha.deposit(500))
    print("withdraw 200  ->", asha.withdraw(200))
    print("bilal can withdraw at most", bilal.available, "(minimum is", bilal.minimum, ")")
    try:
        bilal.withdraw(200)
    except InsufficientFundsError as error:
        print("Refused:", error)
        print("   needed", error.needed, "but available", error.available)
    for bad in (0, -5, "100"):
        try:
            asha.deposit(bad)
        except ValueError as error:
            print(f"deposit({bad!r}) refused: {error}")
    print()

    asha.transfer_to(chitra, 300)
    print("After Asha pays Chitra 300:", asha, "|", chitra)
    try:
        chitra.transfer_to(bilal, 5000)
    except InsufficientFundsError:
        print("Chitra cannot send 5000. Bilal still has", bilal.balance)
    print("Interest at 5% on Asha:", asha.add_interest(5))
    print()

    print("Asha's statement:")
    for line in asha.statement():
        print("  ", line)
    print()

    print("Reading is allowed, writing is not:")
    print("   asha.balance =", asha.balance)
    try:
        asha.balance = 1_000_000
    except AttributeError as error:
        print("   asha.balance = 1000000 ->", type(error).__name__)
    print("Equal accounts compare equal:", BankAccount("Z", 5) == BankAccount("Z", 5))
    print("Different objects, though:", BankAccount("Z", 5) is BankAccount("Z", 5))


if __name__ == "__main__":
    main()
