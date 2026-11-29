"""An ATM with a PIN, a menu, deposits and withdrawals. Amounts are whole rupees."""

PIN = "4321"
MAX_PIN_TRIES = 3
WITHDRAW_STEP = 100        # notes come in hundreds
WITHDRAW_LIMIT = 10_000    # the most one withdrawal may take
OPENING_BALANCE = 10_000

MENU = """
=== ATM ===
1. Check balance
2. Deposit
3. Withdraw
4. Exit"""


def parse_amount(text):
    """Turn what the person typed into a positive whole number, or raise ValueError with a helpful message."""
    try:
        amount = int(text)
    except ValueError:
        raise ValueError("Please type a whole number, such as 500.") from None
    if amount <= 0:
        raise ValueError("The amount must be more than zero.")
    return amount


def deposit(balance, amount):
    """Return the balance after a deposit."""
    return balance + amount


def withdraw(balance, amount):
    """Return the balance after a withdrawal, or raise ValueError saying why it is refused."""
    if amount % WITHDRAW_STEP != 0:
        raise ValueError(f"Amounts must be in multiples of {WITHDRAW_STEP}.")
    if amount > WITHDRAW_LIMIT:
        raise ValueError(f"One withdrawal can be at most {WITHDRAW_LIMIT:,}.")
    if amount > balance:
        raise ValueError("Not enough money in the account.")
    return balance - amount


def ask(prompt, read, write, echo):
    """Ask a question and return what was typed, without spaces at the ends.

    Returns None when the input has run out (EOFError). With echo=True the
    typed line is printed again, which is what makes a conversation that was
    typed into a file read like a conversation at a keyboard.
    """
    try:
        line = read(prompt).strip()
    except EOFError:
        return None
    if echo:
        write(line)
    return line


def check_pin(read, write, echo):
    """Give the person MAX_PIN_TRIES goes at the PIN. True if they get it right."""
    for attempt in range(1, MAX_PIN_TRIES + 1):
        typed = ask("Enter your PIN: ", read, write, echo)
        if typed is None:
            return False
        if typed == PIN:
            return True
        left = MAX_PIN_TRIES - attempt
        write(f"Wrong PIN. {left} {'try' if left == 1 else 'tries'} left." if left else "Wrong PIN. Card blocked.")
    return False


def run_atm(read=input, write=print, echo=False, balance=OPENING_BALANCE):
    """Run the whole conversation and return the final balance.

    `read(prompt)` returns a line typed by the user, and `write(text)` shows
    a line. They default to input and print. Tests pass fakes.
    """
    if not check_pin(read, write, echo):
        write("Goodbye.")
        return balance

    while True:
        write(MENU)
        choice = ask("Choose an option: ", read, write, echo)
        if choice is None:
            write("Input ended. Goodbye.")
            break
        if choice == "4":
            write("Thank you. Goodbye.")
            break
        if choice == "1":
            write(f"Balance: {balance:,}")
        elif choice in ("2", "3"):
            typed = ask("Amount: ", read, write, echo)
            if typed is None:
                write("Input ended. Goodbye.")
                break
            try:
                amount = parse_amount(typed)
                if choice == "2":
                    balance = deposit(balance, amount)
                    write(f"Deposited {amount:,}. New balance: {balance:,}")
                else:
                    balance = withdraw(balance, amount)
                    write(f"Withdrew {amount:,}. New balance: {balance:,}")
            except ValueError as problem:
                write(f"Sorry: {problem}")
        else:
            write(f"'{choice}' is not on the menu. Please type 1, 2, 3 or 4.")
    return balance
