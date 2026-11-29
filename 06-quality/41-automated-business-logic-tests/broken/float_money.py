from decimal import ROUND_HALF_UP, Decimal

print("0.1 + 0.2 == 0.3          :", 0.1 + 0.2 == 0.3)
print("0.1 + 0.2                 :", 0.1 + 0.2)
print("round(2.675, 2) as float  :", round(2.675, 2), "(a shop would charge 2.68)")
total = 0.0
exact = Decimal("0")
for _ in range(10):
    total += 0.1
    exact += Decimal("0.10")
print("ten times 0.10            :", total, "| equals 1.0?", total == 1.0)
print("the same with Decimal     :", exact, "| equals 1.00?", exact == Decimal("1.00"))
print("Decimal('2.675') half-up  :", Decimal("2.675").quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
