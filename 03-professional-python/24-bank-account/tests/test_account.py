import unittest

from account import BankAccount, InsufficientFundsError


class OpeningTest(unittest.TestCase):
    def test_a_new_account(self):
        account = BankAccount("Asha", 100)
        self.assertEqual((account.owner, account.balance), ("Asha", 100))

    def test_default_balance_is_zero(self):
        self.assertEqual(BankAccount("Asha").balance, 0)

    def test_owner_is_trimmed(self):
        self.assertEqual(BankAccount("  Asha ").owner, "Asha")

    def test_an_empty_owner_is_refused(self):
        with self.assertRaises(ValueError):
            BankAccount("   ")

    def test_opening_below_the_minimum_is_refused(self):
        with self.assertRaises(ValueError):
            BankAccount("Asha", 50, minimum=100)

    def test_accounts_do_not_share_their_history(self):
        a, b = BankAccount("A", 10), BankAccount("B", 10)
        a.deposit(5)
        self.assertEqual(a.transaction_count(), 1)
        self.assertEqual(b.transaction_count(), 0)

    def test_the_class_counter_goes_up(self):
        before = BankAccount.accounts_opened
        BankAccount("A")
        BankAccount("B")
        self.assertEqual(BankAccount.accounts_opened, before + 2)


class DepositWithdrawTest(unittest.TestCase):
    def test_deposit(self):
        account = BankAccount("A", 100)
        self.assertEqual(account.deposit(50), 150)

    def test_withdraw(self):
        account = BankAccount("A", 100)
        self.assertEqual(account.withdraw(30), 70)

    def test_withdraw_everything(self):
        account = BankAccount("A", 100)
        account.withdraw(100)
        self.assertEqual(account.balance, 0)

    def test_overdraft_is_refused_and_the_balance_is_unchanged(self):
        account = BankAccount("A", 100)
        with self.assertRaises(InsufficientFundsError):
            account.withdraw(100.01)
        self.assertEqual(account.balance, 100)

    def test_the_minimum_balance_is_protected(self):
        account = BankAccount("A", 150, minimum=100)
        self.assertEqual(account.available, 50)
        with self.assertRaises(InsufficientFundsError):
            account.withdraw(51)

    def test_error_carries_the_numbers(self):
        account = BankAccount("A", 100)
        try:
            account.withdraw(500)
        except InsufficientFundsError as error:
            self.assertEqual((error.needed, error.available), (500, 100))
            self.assertIn("only 100.00 available", str(error))

    def test_bad_amounts_are_refused(self):
        account = BankAccount("A", 100)
        for amount in (0, -1, "10", None):
            with self.assertRaises(ValueError, msg=repr(amount)):
                account.deposit(amount)
            with self.assertRaises(ValueError, msg=repr(amount)):
                account.withdraw(amount)

    def test_pennies_do_not_drift(self):
        account = BankAccount("A")
        for _ in range(10):
            account.deposit(0.10)
        self.assertEqual(account.balance, 1.0)

    def test_interest(self):
        account = BankAccount("A", 200)
        self.assertEqual(account.add_interest(5), 10)
        self.assertEqual(account.balance, 210)

    def test_zero_interest_adds_no_history(self):
        account = BankAccount("A", 200)
        account.add_interest(0)
        self.assertEqual(account.transaction_count(), 0)


class TransferTest(unittest.TestCase):
    def test_transfer_moves_money(self):
        a, b = BankAccount("A", 100), BankAccount("B", 0)
        a.transfer_to(b, 40)
        self.assertEqual((a.balance, b.balance), (60, 40))

    def test_failed_transfer_changes_nothing(self):
        a, b = BankAccount("A", 10), BankAccount("B", 0)
        with self.assertRaises(InsufficientFundsError):
            a.transfer_to(b, 40)
        self.assertEqual((a.balance, b.balance), (10, 0))

    def test_transfer_to_yourself_changes_nothing(self):
        a = BankAccount("A", 100)
        a.transfer_to(a, 30)
        self.assertEqual(a.balance, 100)


class DescribeTest(unittest.TestCase):
    def test_str_is_for_people(self):
        self.assertEqual(str(BankAccount("Asha", 5)), "Asha: 5.00")

    def test_repr_is_for_programmers(self):
        self.assertEqual(repr(BankAccount("Asha", 5, minimum=1)), "BankAccount('Asha', 5, minimum=1)")

    def test_balance_cannot_be_set_directly(self):
        account = BankAccount("A", 5)
        with self.assertRaises(AttributeError):
            account.balance = 1000

    def test_equality_by_value(self):
        self.assertEqual(BankAccount("A", 5), BankAccount("A", 5))
        self.assertNotEqual(BankAccount("A", 5), BankAccount("A", 6))
        self.assertNotEqual(BankAccount("A", 5), "A")

    def test_statement_lines(self):
        account = BankAccount("A", 100)
        account.deposit(50)
        account.withdraw(20)
        lines = account.statement()
        self.assertEqual(len(lines), 3)
        self.assertTrue(lines[0].startswith("deposit"))
        self.assertTrue(lines[-1].endswith("130.00"))

    def test_from_text(self):
        account = BankAccount.from_text("Chitra:75.5")
        self.assertEqual((account.owner, account.balance), ("Chitra", 75.5))
        self.assertEqual(BankAccount.from_text("Dev").balance, 0)

    def test_the_static_helper(self):
        self.assertTrue(BankAccount.is_valid_amount(1))
        self.assertFalse(BankAccount.is_valid_amount(0))
        self.assertFalse(BankAccount.is_valid_amount("5"))


if __name__ == "__main__":
    unittest.main()
