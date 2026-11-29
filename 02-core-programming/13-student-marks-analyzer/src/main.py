"""One class of eight students, analysed step by step."""
import analyzer

NAMES = ["Asha", "Bilal", "Chitra", "Dev", "Esha", "Farid", "Gita", "Hari"]
MARKS = [92, 75, 59, 40, 39, 88, 75, 67]


def main():
    names = list(NAMES)          # list(...) makes a copy, so the constants stay as they are
    marks = list(MARKS)

    print("Marks:", marks)
    print("First and last:", marks[0], marks[-1])
    print("Middle three:", marks[2:5])
    print("Every second mark:", marks[::2])
    print("Reversed:", marks[::-1])
    print()

    print("Total:", analyzer.total(marks))
    print(f"Average: {analyzer.average(marks):.2f}")
    print("Median:", analyzer.median(marks))
    print("Top three:", analyzer.top(marks, 3))
    print("Original unchanged:", marks == MARKS)
    print()

    best, worst = analyzer.best_and_worst(names, marks)
    print("Best:", best)
    print("Worst:", worst)
    print("Above average:", analyzer.above_average(names, marks))
    print("Counts (90+, 75-89, 40-74, <40):", analyzer.grade_counts(marks))
    print()

    print("Ranking:")
    for place, (name, mark) in enumerate(analyzer.ranking(names, marks), start=1):
        print(f"  {place}. {name:<7}{mark:>4}")
    print()

    print("With a 5 mark curve:", analyzer.with_curve(marks, 5))
    print("Still the same:", marks == MARKS)
    print()

    analyzer.add_late_mark(marks, names, "Ishaan", 81)
    print("After a late student:", len(marks), "marks, last three", analyzer.last_three(marks))
    removed = analyzer.drop_student(names, marks, "Dev")
    print("Dropped Dev, who had", removed, "- now", len(marks), "students")
    marks.insert(0, 100)
    print("insert(0, 100) puts a mark first:", marks[:3])
    print("Is 59 in the list?", 59 in marks, "| how many 75s?", marks.count(75))


if __name__ == "__main__":
    main()
