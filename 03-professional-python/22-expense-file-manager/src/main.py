"""Builds a small expenses file in a temporary folder and shows what is inside."""
import tempfile
from pathlib import Path

import expenses as ex


def show_file(path):
    print(f"--- {Path(path).name}")
    print(Path(path).read_text(encoding="utf-8").rstrip())
    print()


def main():
    with tempfile.TemporaryDirectory() as folder:       # the folder and its files vanish at the end
        csv_path = Path(folder) / "expenses.csv"        # `/` joins path pieces on every operating system

        print("Does the file exist yet?", csv_path.exists())
        print("read_or_empty on a missing file:", ex.read_or_empty(csv_path))
        print()

        first = [ex.make_expense("2026-03-02", "Food", 250.5, "lunch"),
                 ex.make_expense("2026-03-05", "Travel", 1200, "train"),
                 ex.make_expense("2026-03-09", "Food", 99.99, "snacks")]
        ex.write_expenses(csv_path, first)
        ex.append_expense(csv_path, ex.make_expense("2026-04-01", "Rent", 15000, "April, paid early"))
        show_file(csv_path)

        # Simulate a file that someone edited by hand and broke.
        with open(csv_path, "a", encoding="utf-8") as file:
            file.write("2026-04-31,food,10,no such day\n")
            file.write("2026-04-02,food,twelve,not a number\n")
            file.write("2026-04-03,,40,no category\n")

        good, problems = ex.read_expenses(csv_path)
        print("Read", len(good), "good lines and", len(problems), "problems:")
        for problem in problems:
            print("  ", problem)
        print("Lines in the file, header included:", ex.count_lines(csv_path))
        print()

        print("Totals by category:", ex.totals_by_category(good))
        print("March total:", ex.month_total(good, "2026-03"))
        print("April total:", ex.month_total(good, "2026-04"))
        print()

        json_path = Path(folder) / "summary.json"
        ex.save_summary(json_path, good)
        show_file(json_path)
        print("Round trip equal:", ex.load_summary(json_path) == {"count": 4, "total": 16550.49,
                                                                 "by_category": ex.totals_by_category(good)})

        print("Files in the folder:", sorted(p.name for p in Path(folder).iterdir()))
    print("After the with block the folder exists:", Path(folder).exists())


if __name__ == "__main__":
    main()
