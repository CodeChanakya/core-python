"""Worked answers to exercises 2, 4 and 6."""
from atm import WITHDRAW_STEP


def notes_for(amount, step=WITHDRAW_STEP):
    """Exercise 2: how many notes of `step` rupees make `amount`? Only whole numbers of notes."""
    if amount % step != 0:
        raise ValueError(f"{amount} is not a multiple of {step}")
    return amount // step


def mini_statement(history, count=3):
    """Exercise 4: the last `count` transactions, newest first, one per line."""
    return "\n".join(reversed(history[-count:]))


def ask_number(read, prompt="Number: ", tries=3):
    """Exercise 6: keep asking until the person types a whole number, up to `tries` times; then None."""
    for _ in range(tries):
        try:
            return int(read(prompt))
        except ValueError:
            continue
    return None
