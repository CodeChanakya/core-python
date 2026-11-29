import unittest

from payments import (CashOnDelivery, CreditCard, PaymentError, PaymentMethod, Receipt, UPI,
                      Voucher, Wallet, pay_first_that_works, total_fees)


def every_method():
    """A fresh, well-funded example of each class, for the contract tests."""
    return [CreditCard("1111", 100_000), UPI("a@bank", 100_000), Wallet(100_000), CashOnDelivery()]


class ContractTest(unittest.TestCase):
    """The same checks run against EVERY payment method. A new class that fails them breaks the contract."""

    def test_every_method_is_a_payment_method(self):
        for method in every_method():
            self.assertIsInstance(method, PaymentMethod)

    def test_every_method_has_a_text_name(self):
        for method in every_method():
            self.assertIsInstance(method.name, str)
            self.assertTrue(method.name)
            self.assertEqual(str(method), method.name)

    def test_process_returns_a_receipt_that_adds_up(self):
        for method in every_method():
            receipt = method.process(1000)
            self.assertIsInstance(receipt, Receipt, method.name)
            self.assertEqual(receipt.amount, 1000)
            self.assertEqual(receipt.total, receipt.amount + receipt.fee, method.name)
            self.assertEqual(receipt.method, method.name)

    def test_every_method_refuses_bad_amounts(self):
        for method in every_method():
            for bad in (0, -1, 9.5, "100", None, True):
                with self.assertRaises(PaymentError, msg=f"{method.name} {bad!r}"):
                    method.process(bad)

    def test_fee_is_never_negative(self):
        for method in every_method():
            self.assertGreaterEqual(method.fee(1000), 0)


class AbstractTest(unittest.TestCase):
    def test_the_base_class_cannot_be_created(self):
        with self.assertRaises(TypeError):
            PaymentMethod()

    def test_a_subclass_missing_a_method_cannot_be_created(self):
        class Incomplete(PaymentMethod):
            @property
            def name(self):
                return "x"                 # charge() is missing

        with self.assertRaises(TypeError):
            Incomplete()

    def test_a_complete_subclass_can_be_created(self):
        class Free(PaymentMethod):
            name = "free"

            def charge(self, total):
                pass

        self.assertEqual(Free().process(5).total, 5)

    def test_the_abstract_names(self):
        self.assertEqual(sorted(PaymentMethod.__abstractmethods__), ["charge", "name"])


class EachMethodTest(unittest.TestCase):
    def test_card_fee_is_two_percent_rounded_down(self):
        card = CreditCard("1111", 10_000)
        self.assertEqual(card.fee(1000), 20)
        self.assertEqual(card.fee(99), 1)

    def test_card_limit(self):
        card = CreditCard("1111", 1000)
        card.process(900)                              # 900 + 18 fee
        with self.assertRaisesRegex(PaymentError, "limit"):
            card.process(100)
        self.assertEqual(card.spent, 918)

    def test_card_needs_exactly_four_digits(self):
        for bad in ("12", "12345", "abcd", 1234):
            with self.assertRaises(ValueError, msg=repr(bad)):
                CreditCard(bad, 100)

    def test_upi_balance(self):
        upi = UPI("a@bank", 500)
        upi.process(500)
        self.assertEqual(upi.balance, 0)
        with self.assertRaises(PaymentError):
            upi.process(1)

    def test_upi_id_format(self):
        for bad in ("abc", "@bank", "a@", ""):
            with self.assertRaises(ValueError, msg=repr(bad)):
                UPI(bad, 0)

    def test_wallet_never_goes_negative(self):
        wallet = Wallet(100)
        with self.assertRaises(PaymentError):
            wallet.process(101)
        self.assertEqual(wallet.balance, 100)

    def test_cash_on_delivery_has_a_flat_fee_and_never_refuses_a_good_amount(self):
        receipt = CashOnDelivery().process(10)
        self.assertEqual((receipt.fee, receipt.total), (40, 50))

    def test_a_refused_payment_does_not_change_the_balance(self):
        wallet = Wallet(50)
        with self.assertRaises(PaymentError):
            wallet.process(60)
        self.assertEqual(wallet.balance, 50)


class CheckoutTest(unittest.TestCase):
    def test_first_that_works_wins(self):
        receipt, failures = pay_first_that_works([Wallet(10), Wallet(500)], 100)
        self.assertEqual(receipt.total, 100)
        self.assertEqual(len(failures), 1)

    def test_no_failures_when_the_first_works(self):
        _, failures = pay_first_that_works([Wallet(500), Wallet(500)], 100)
        self.assertEqual(failures, [])

    def test_all_fail(self):
        with self.assertRaisesRegex(PaymentError, "wallet: .*; wallet: "):
            pay_first_that_works([Wallet(1), Wallet(2)], 100)

    def test_no_methods(self):
        with self.assertRaisesRegex(PaymentError, "no payment methods"):
            pay_first_that_works([], 100)

    def test_duck_typing_accepts_any_object_with_process(self):
        voucher = Voucher("X", 500)
        receipt, _ = pay_first_that_works([voucher], 300)
        self.assertEqual((receipt.method, receipt.total, voucher.value), ("voucher X", 300, 200))
        self.assertNotIsInstance(voucher, PaymentMethod)

    def test_total_fees_changes_nothing(self):
        wallet, card = Wallet(500), CreditCard("1111", 5000)
        self.assertEqual(total_fees([wallet, card], 1000), {"wallet": 0, "card ending 1111": 20})
        self.assertEqual((wallet.balance, card.spent), (500, 0))


if __name__ == "__main__":
    unittest.main()
