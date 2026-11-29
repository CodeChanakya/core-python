"""Text for people to read."""
from .model import Ledger
from .types import Cents, Style


def format_cents(amount: Cents, style: Style = "plain") -> str:
    """Cents(123456) -> '$1,234.56'. In 'accounting' style a negative amount is shown as ($12.00)."""
    whole, part = divmod(abs(amount), 100)
    text = f"${whole:,}.{part:02d}"
    if amount < 0:
        return f"({text})" if style == "accounting" else f"-{text}"
    return text


def statement(ledger: Ledger) -> str:
    lines = [
        f"{entry.day.isoformat()}  {entry.memo:<13}{format_cents(entry.amount):>10}  {entry.source} -> {entry.target}"
        for entry in ledger.entries
    ]
    lines.append("")
    lines.extend(f"{name:<10}{format_cents(balance, 'accounting'):>12}" for name, balance in ledger.balances().items())
    return "\n".join(lines)
