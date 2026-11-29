"""Checks a few snippets of code and a few names, and prints what Python says."""
from syntax_check import check_name, check_source, count_statements

SNIPPETS = [
    ("a correct line", 'print("hello")'),
    ("missing colon", "if True\n    print(1)"),
    ("not indented", "if True:\nprint(1)"),
    ("too much indent", "x = 1\n    y = 2"),
    ("unclosed bracket", "total = (1 +\n         2"),
    ("a line continued with a backslash", "total = 1 + \\\n        2"),
    ("a keyword as a name", "class = 5"),
]

NAMES = ["total_price", "TotalPrice", "2fast", "for", "_hidden", "total price"]


def main():
    print("Is this code valid?")
    for label, source in SNIPPETS:
        print(f"  {label:<34} {check_source(source)}")
    print()
    print("Is this a good name?")
    for name in NAMES:
        print(f"  {name!r:<14} {check_name(name)}")
    print()
    one_line = "a = 1; b = 2; c = a + b"
    several_lines = "total = (1 +\n         2 +\n         3)"
    print(f"Three statements on one line: {count_statements(one_line)} statements")
    print(f"One statement on three lines: {count_statements(several_lines)} statement")


if __name__ == "__main__":
    main()
