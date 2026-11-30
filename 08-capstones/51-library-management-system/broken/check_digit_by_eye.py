def last_digit_only(text):
    return text[-1].isdigit()                # "looks like an ISBN: it ends in a digit"


def check_digit(first12):
    total = sum(int(d) * (3 if i % 2 else 1) for i, d in enumerate(first12))
    return (10 - total % 10) % 10


good, one_digit_wrong, swapped = "9780131103627", "9780131103628", "9780131103267"
for label, text in [("correct", good), ("last digit changed", one_digit_wrong), ("two digits swapped", swapped)]:
    print(f"{label:<20}{text}  looks fine: {last_digit_only(text)!s:<6} check digit agrees: {check_digit(text[:12]) == int(text[-1])}")
print("The check digit exists to catch typing mistakes. A real check catches a changed digit and a swap.")
