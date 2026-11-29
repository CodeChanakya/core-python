"""Turning an invoice into text, printing it, and saving it."""
from pathlib import Path

from .money import fmt


def render(invoice):
    rows = [("Subtotal", invoice.subtotal)]
    if invoice.bulk:
        rows.append(("Bulk discount", -invoice.bulk))
    if invoice.coupon:
        rows.append((f"Coupon {invoice.coupon_code}", -invoice.coupon))
    rows += [(f"Tax ({invoice.region})", invoice.tax), ("Shipping", invoice.shipping), ("TOTAL", invoice.total)]
    return "\n".join(f"{label:<18}{fmt(amount):>12}" for label, amount in rows)


def print_receipt(invoice):
    print(render(invoice))


def save_receipt(invoice, folder, number):
    """Write receipt-0001.txt (and so on) into `folder`, creating it if needed. Returns the path."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"receipt-{number:04d}.txt"
    path.write_text(render(invoice) + "\n", encoding="utf-8")
    return path
