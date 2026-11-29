"""Three days of visits."""
import tracker

MONDAY_VISITS = ["asha", "bilal", "chitra", "asha", "dev", "bilal", "asha"]
TUESDAY_VISITS = ["asha", "esha", "dev", "farid", "esha"]
WEDNESDAY_VISITS = ["asha", "dev", "gita", "bilal"]


def show(label, people):
    print(f"{label:<28}{sorted(people)}")      # sorted() turns the set into a list in a fixed order


def main():
    print("Monday had", len(MONDAY_VISITS), "visits.")
    monday = tracker.unique(MONDAY_VISITS)
    tuesday = tracker.unique(TUESDAY_VISITS)
    wednesday = tracker.unique(WEDNESDAY_VISITS)
    print("But only", len(monday), "different people.")
    print()

    show("Monday:", monday)
    show("Tuesday:", tuesday)
    show("Wednesday:", wednesday)
    print()

    show("Mon and Tue (&):", tracker.returning(monday, tuesday))
    show("New on Tuesday (-):", tracker.new_visitors(tuesday, monday))
    show("Lost after Monday (-):", tracker.lost_visitors(monday, tuesday))
    show("Either day (|):", monday | tuesday)
    show("One day only (^):", tracker.came_on_one_side_only(monday, tuesday))
    print()

    show("Ever seen:", tracker.ever_seen(monday, tuesday, wednesday))
    show("Came every day:", tracker.came_every_day(monday, tuesday, wednesday))
    show("Came exactly once:", tracker.came_exactly_once(monday, tuesday, wednesday))
    print("Is asha a regular?", tracker.is_regular("asha", monday, tuesday, wednesday))
    print("Is bilal a regular?", tracker.is_regular("bilal", monday, tuesday, wednesday))
    team = {"asha", "dev"}
    print("Did the whole team come on Wednesday?", tracker.all_of_group_came(team, wednesday))
    print()

    visitors = set()
    visitors.add("zoya")
    visitors.add("zoya")
    print("Adding zoya twice leaves", len(visitors), "item.")
    visitors.discard("nobody")                  # discard is quiet when the item is missing
    print("discard of a missing item: fine")
    print("An empty set is written set(), not {}:", type({}).__name__, type(set()).__name__)


if __name__ == "__main__":
    main()
