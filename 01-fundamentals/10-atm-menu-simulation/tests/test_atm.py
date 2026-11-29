import unittest

from atm import (MAX_PIN_TRIES, OPENING_BALANCE, deposit, parse_amount,
                 run_atm, withdraw)


def conversation(*typed):
    """Play a list of typed lines into the ATM. Returns (what it printed, final balance)."""
    lines = iter(typed)
    shown = []

    def read(prompt):
        shown.append(prompt)          # the prompt is part of what the user sees
        return next(lines)            # StopIteration is turned into EOFError below

    def safe_read(prompt):
        try:
            return read(prompt)
        except StopIteration:
            raise EOFError from None

    balance = run_atm(safe_read, shown.append, echo=False)
    return shown, balance


class ParseAmountTest(unittest.TestCase):
    def test_plain(self):
        self.assertEqual(parse_amount("500"), 500)

    def test_spaces_are_fine(self):
        self.assertEqual(parse_amount(" 500 "), 500)

    def test_words_decimals_and_empty_are_refused(self):
        for text in ("abc", "5.5", "", "1,000"):
            with self.assertRaises(ValueError, msg=text):
                parse_amount(text)

    def test_zero_and_negative_are_refused(self):
        for text in ("0", "-100"):
            with self.assertRaises(ValueError, msg=text):
                parse_amount(text)

    def test_the_message_does_not_show_the_python_error(self):
        with self.assertRaises(ValueError) as caught:
            parse_amount("abc")
        self.assertNotIn("invalid literal", str(caught.exception))


class RulesTest(unittest.TestCase):
    def test_deposit(self):
        self.assertEqual(deposit(1000, 250), 1250)

    def test_withdraw(self):
        self.assertEqual(withdraw(5000, 1200), 3800)

    def test_withdraw_the_whole_balance(self):
        self.assertEqual(withdraw(3000, 3000), 0)

    def test_not_in_hundreds(self):
        with self.assertRaisesRegex(ValueError, "multiples of 100"):
            withdraw(5000, 150)

    def test_over_the_limit(self):
        with self.assertRaisesRegex(ValueError, "at most 10,000"):
            withdraw(50_000, 10_100)

    def test_the_limit_itself_is_allowed(self):
        self.assertEqual(withdraw(50_000, 10_000), 40_000)

    def test_more_than_the_balance(self):
        with self.assertRaisesRegex(ValueError, "Not enough"):
            withdraw(500, 600)


class ConversationTest(unittest.TestCase):
    def test_exit_straight_away(self):
        shown, balance = conversation("4321", "4")
        self.assertEqual(balance, OPENING_BALANCE)
        self.assertEqual(shown[-1], "Thank you. Goodbye.")

    def test_check_balance(self):
        shown, _ = conversation("4321", "1", "4")
        self.assertIn("Balance: 10,000", shown)

    def test_deposit_then_withdraw(self):
        shown, balance = conversation("4321", "2", "500", "3", "200", "4")
        self.assertEqual(balance, 10_300)
        self.assertIn("Deposited 500. New balance: 10,500", shown)
        self.assertIn("Withdrew 200. New balance: 10,300", shown)

    def test_a_bad_amount_does_not_change_the_balance_and_the_menu_returns(self):
        shown, balance = conversation("4321", "3", "150", "1", "4")
        self.assertEqual(balance, OPENING_BALANCE)
        self.assertIn("Sorry: Amounts must be in multiples of 100.", shown)
        self.assertIn("Balance: 10,000", shown)

    def test_text_instead_of_a_number(self):
        shown, balance = conversation("4321", "2", "lots", "4")
        self.assertEqual(balance, OPENING_BALANCE)
        self.assertIn("Sorry: Please type a whole number, such as 500.", shown)

    def test_an_unknown_menu_choice(self):
        shown, _ = conversation("4321", "9", "4")
        self.assertIn("'9' is not on the menu. Please type 1, 2, 3 or 4.", shown)

    def test_an_empty_line_is_an_unknown_choice_not_a_crash(self):
        shown, _ = conversation("4321", "", "4")
        self.assertIn("'' is not on the menu. Please type 1, 2, 3 or 4.", shown)

    def test_spaces_around_a_choice_are_ignored(self):
        shown, _ = conversation("4321", "  1  ", "4")
        self.assertIn("Balance: 10,000", shown)


class PinTest(unittest.TestCase):
    def test_a_wrong_pin_then_the_right_one(self):
        shown, _ = conversation("1111", "4321", "4")
        self.assertIn("Wrong PIN. 2 tries left.", shown)
        self.assertIn("Thank you. Goodbye.", shown)

    def test_three_wrong_pins_block_the_card_and_no_menu_is_shown(self):
        shown, balance = conversation("1", "2", "3")
        self.assertIn("Wrong PIN. 1 try left.", shown)
        self.assertIn("Wrong PIN. Card blocked.", shown)
        self.assertNotIn("=== ATM ===", " ".join(shown))
        self.assertEqual(balance, OPENING_BALANCE)
        self.assertEqual(MAX_PIN_TRIES, 3)


class InputEndsTest(unittest.TestCase):
    def test_input_ending_at_the_menu_is_a_polite_goodbye(self):
        shown, _ = conversation("4321")
        self.assertEqual(shown[-1], "Input ended. Goodbye.")

    def test_input_ending_at_the_amount_prompt(self):
        shown, _ = conversation("4321", "2")
        self.assertEqual(shown[-1], "Input ended. Goodbye.")

    def test_input_ending_at_the_pin(self):
        shown, balance = conversation()
        self.assertEqual(shown[-1], "Goodbye.")
        self.assertEqual(balance, OPENING_BALANCE)


if __name__ == "__main__":
    unittest.main()
