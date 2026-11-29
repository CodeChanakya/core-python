"""Five ways to pay, a checkout that tries them in order, and the errors the base class gives."""
from payments import (CashOnDelivery, CreditCard, PaymentError, PaymentMethod, UPI,
                      Voucher, Wallet, pay_first_that_works, total_fees)


def main():
    card = CreditCard("4417", limit=5000)
    upi = UPI("asha@okbank", balance=1200)
    wallet = Wallet(300)
    cod = CashOnDelivery()

    print("One call, four behaviours: process(1000)")
    for method in (card, upi, wallet, cod):
        try:
            print(f"   {str(method):<24}", method.process(1000))
        except PaymentError as error:
            print(f"   {str(method):<24} refused: {error}")
    print()

    print("State after that: card spent", card.spent, "| UPI balance", upi.balance,
          "| wallet", wallet.balance)
    print("Fees for 1000:", total_fees([card, upi, wallet, cod], 1000))
    print()

    print("Checkout for 2000, trying methods in order:")
    receipt, failures = pay_first_that_works([wallet, upi, card], 2000)
    for line in failures:
        print("   failed:", line)
    print("   paid with:", receipt.method, "| total", receipt.total)
    print()

    print("Duck typing: a Voucher is not a PaymentMethod...")
    voucher = Voucher("DIWALI", 500)
    print("   isinstance(voucher, PaymentMethod):", isinstance(voucher, PaymentMethod))
    receipt, failures = pay_first_that_works([voucher], 300)
    print("   ...but the checkout accepts it:", receipt)
    print()

    print("What the contract refuses:")
    for label, action in (
        ("PaymentMethod()", lambda: PaymentMethod()),
        ("CreditCard('12', 100)", lambda: CreditCard("12", 100)),
        ("UPI('no-at-sign', 0)", lambda: UPI("no-at-sign", 0)),
    ):
        try:
            action()
        except (TypeError, ValueError) as error:
            print(f"   {label:<22} -> {type(error).__name__}")
    for amount in (0, -50, 99.5, True):
        try:
            wallet.process(amount)
        except PaymentError as error:
            print(f"   process({amount!r:<5}) -> {error}")
    print()

    print("Abstract members of PaymentMethod:", sorted(PaymentMethod.__abstractmethods__))
    print("All four are PaymentMethods:", all(isinstance(m, PaymentMethod) for m in (card, upi, wallet, cod)))


if __name__ == "__main__":
    main()
