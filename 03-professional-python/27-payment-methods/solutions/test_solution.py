import unittest

from payments import CashOnDelivery, CreditCard, PaymentError, PaymentMethod, Wallet
from solution import GiftCard, NetBanking, cheapest_method


class SolutionTest(unittest.TestCase):
    def test_net_banking_follows_the_contract(self):
        method = NetBanking("Okay", 1000)
        receipt = method.process(500)
        self.assertEqual((receipt.fee, receipt.total, method.balance), (10, 510, 490))
        self.assertIsInstance(method, PaymentMethod)

    def test_net_banking_refuses_when_short(self):
        with self.assertRaises(PaymentError):
            NetBanking("Okay", 100).process(500)

    def test_gift_card_can_be_used_twice(self):
        card = GiftCard(500)
        card.process(200)
        card.process(200)
        self.assertEqual(card.value, 100)
        with self.assertRaises(PaymentError):
            card.process(200)

    def test_cheapest_method(self):
        methods = [CreditCard("1111", 9999), CashOnDelivery(), Wallet(100)]
        self.assertEqual(cheapest_method(methods, 1000).name, "wallet")

    def test_cheapest_of_nothing(self):
        self.assertIsNone(cheapest_method([], 100))


if __name__ == "__main__":
    unittest.main()
