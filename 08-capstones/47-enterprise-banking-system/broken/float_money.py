total = 0.0
for _ in range(10):
    total += 0.10                       # ten deposits of ten cents

print("ten deposits of 0.10 give   :", total)
print("is that exactly 1.00?       :", total == 1.0)
print("the same, in whole cents    :", sum([10] * 10), "->", sum([10] * 10) == 100)
print("A float cannot hold 0.10 exactly. Keep cents in an int, and parse text with Decimal.")
