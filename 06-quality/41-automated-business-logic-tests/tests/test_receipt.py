from pricing.checkout import checkout
from pricing.receipt import print_receipt, render, save_receipt


def test_a_plain_receipt_has_no_discount_lines(small_cart, today):
    text = render(checkout(small_cart, region="CA", today=today))
    assert "Bulk discount" not in text
    assert "Coupon" not in text
    assert text.splitlines()[-1].split() == ["TOTAL", "$25.83"]


def test_discount_lines_are_shown_as_negative(big_cart, today, save10):
    lines = render(checkout(big_cart, region="CA", today=today, coupon=save10)).splitlines()
    assert lines[1].split() == ["Bulk", "discount", "$-3.50"]
    assert lines[2].split() == ["Coupon", "SAVE10", "$-6.65"]


def test_every_line_is_the_same_width(big_cart, today, save10):
    widths = {len(line) for line in render(checkout(big_cart, region="CA", today=today, coupon=save10)).splitlines()}
    assert widths == {30}


def test_print_receipt_writes_to_the_screen(small_cart, today, capsys):
    print_receipt(checkout(small_cart, region="NY", today=today))
    out = capsys.readouterr().out
    assert "Tax (NY)" in out
    assert out.endswith("\n")


def test_save_receipt_creates_the_folder_and_numbers_the_file(small_cart, today, receipts):
    invoice = checkout(small_cart, region="CA", today=today)
    path = save_receipt(invoice, receipts, 7)
    assert path == receipts / "receipt-0007.txt"
    assert path.read_text(encoding="utf-8") == render(invoice) + "\n"


def test_saving_twice_keeps_both(small_cart, today, receipts):
    invoice = checkout(small_cart, region="CA", today=today)
    save_receipt(invoice, receipts, 1)
    save_receipt(invoice, receipts, 2)
    assert sorted(p.name for p in receipts.iterdir()) == ["receipt-0001.txt", "receipt-0002.txt"]
