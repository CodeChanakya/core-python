"""Messy sign-ups go in, tidy data comes out."""
import cleaning

RAW_NAMES = ["  asha rao ", "BILAL", "", "   ", "chitra  nair", "dev"]
RAW_AGES = ["34", " 17", "abc", "", "21", "18", "-5", "9"]
RAW_EMAILS = ["Asha@Mail.com ", "asha@mail.com", "BILAL@mail.com", "not-an-email", " dev@mail.com"]


def main():
    names = cleaning.clean_names(RAW_NAMES)
    print("Names:", names)
    print("Same result as the loop:", names == cleaning.loop_version_of_clean_names(RAW_NAMES))
    print("Initials:", cleaning.initials(names))
    print("Lengths:", cleaning.name_to_length(names))
    print()

    ages = cleaning.to_ints(RAW_AGES)
    print("Ages:", ages)
    print("Adults:", cleaning.adults(ages))
    print("Labels:", cleaning.age_labels(ages))
    print("Any minor?", cleaning.any_minor(ages))
    print("Total age:", cleaning.total_age(ages))
    print()

    emails = cleaning.unique_emails(RAW_EMAILS)
    print("Emails:", sorted(emails))
    print("Raw count:", len(RAW_EMAILS), "| clean count:", len(emails))
    print()

    print("Squares of 1 to 5:", cleaning.squares(range(1, 6)))
    print("Flatten:", cleaning.flatten([[1, 2], [3], [], [4, 5]]))
    print("Transpose:", cleaning.transpose([[1, 2, 3], [4, 5, 6]]))
    print()

    lazy = (n * n for n in range(1, 4))
    print("A generator is not a list:", type(lazy).__name__)
    print("Its values, once:", list(lazy))
    print("Used up, so now:", list(lazy))


if __name__ == "__main__":
    main()
