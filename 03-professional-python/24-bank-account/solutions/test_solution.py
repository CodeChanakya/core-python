import unittest

from account import BankAccount, InsufficientFundsError
from solution import SavingsAccount, richest, total_balance


class SolutionTest(unittest.TestCase):
    def test_savings_limit(self):
        account = SavingsAccount("A", 100, limit=2)
        account.withdraw(10)
        account.withdraw(10)
        with self.assertRaises(InsufficientFundsError):
            account.withdraw(10)
        self.assertEqual(account.balance, 80)

    def test_savings_is_still_a_bank_account(self):
        self.assertIsInstance(SavingsAccount("A"), BankAccount)

    def test_total_balance(self):
        self.assertEqual(total_balance([BankAccount("A", 10.5), BankAccount("B", 20.25)]), 30.75)
        self.assertEqual(total_balance([]), 0)

    def test_richest(self):
        a, b, c = BankAccount("A", 5), BankAccount("B", 50), BankAccount("C", 50)
        self.assertIs(richest([a, b, c]), b)
        self.assertIsNone(richest([]))


if __name__ == "__main__":
    unittest.main()
