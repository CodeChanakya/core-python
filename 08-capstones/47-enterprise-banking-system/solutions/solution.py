"""Worked answers to exercises 2, 3 and 5. They stand alone: each takes a plain sqlite3 connection."""
import sqlite3
from decimal import Decimal, InvalidOperation


def parse_amount(text):
    """Exercise 2: '12.5' -> 1250. Refuse zero, negatives, more than 2 decimals, and anything that is not a number."""
    try:
        value = Decimal(text.strip())
    except (InvalidOperation, AttributeError):
        raise ValueError(f"{text!r} is not an amount") from None
    if not value.is_finite() or value <= 0:
        raise ValueError("amount must be a positive number")
    cents = value * 100
    if cents != cents.to_integral_value():
        raise ValueError("no more than 2 decimal places")
    return int(cents)


def top_balances(conn, count):
    """Exercise 3: the `count` richest accounts as (id, owner, balance_cents), biggest first, ties by id. The count is a parameter."""
    rows = conn.execute(
        "SELECT id, owner, balance_cents FROM accounts ORDER BY balance_cents DESC, id LIMIT ?", (max(count, 0),))
    return [tuple(row) for row in rows]


def transfer_all_or_nothing(conn, moves):
    """Exercise 5: moves is a list of (source_id, target_id, cents). Either every move happens, or none does."""
    with conn:                                                    # ONE transaction around the whole list
        for source, target, cents in moves:
            cursor = conn.execute(
                "UPDATE accounts SET balance_cents = balance_cents - ? WHERE id = ? AND balance_cents >= ?", (cents, source, cents))
            if cursor.rowcount != 1:
                raise ValueError(f"account {source} cannot pay {cents}")                # leaving the block rolls back every earlier move
            cursor = conn.execute("UPDATE accounts SET balance_cents = balance_cents + ? WHERE id = ?", (cents, target))
            if cursor.rowcount != 1:
                raise ValueError(f"account {target} does not exist")
