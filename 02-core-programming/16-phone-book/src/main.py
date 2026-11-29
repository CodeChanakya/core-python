"""A short session with a phone book."""
import phonebook as pb


def main():
    book = pb.new_book()
    pb.add_contact(book, "Asha", "98450 11111", "Pune")
    pb.add_contact(book, "Bilal", "98450 22222", "Delhi")
    pb.add_contact(book, "Chitra", "98450 33333", "Pune")
    pb.add_contact(book, "Dev", "98450 44444", "Chennai")
    pb.add_contact(book, "Anil", "98450 55555")
    print("Contacts:", len(book))
    print("Asha's entry:", book["Asha"])
    print()

    print("find('Bilal'):", pb.find(book, "Bilal"))
    print("find('Zara'):", pb.find(book, "Zara"))
    print("'Dev' in book:", "Dev" in book, "| 'dev' in book:", "dev" in book)
    print()

    pb.update_number(book, "Dev", "98450 99999")
    print("Dev's new number:", pb.find(book, "Dev"))
    pb.rename(book, "Anil", "Anilkumar")
    print("After rename:", sorted(book))
    gone = pb.remove(book, "Bilal")
    print("Removed:", gone)
    print("Removing again gives:", pb.remove(book, "Bilal"))
    print()

    print("Search 'an':", pb.search(book, "an"))
    print("By city:")
    for city, names in sorted(pb.by_city(book).items()):
        print(f"  {city:<8}{names}")
    print("Letter counts:", sorted(pb.letter_counts(book).items()))
    print()

    print("Keys:", list(book.keys()))
    print("Numbers:", list(pb.numbers_only(book).values()))
    print("Looping with items():")
    for name, details in book.items():
        print(f"  {name:<10}{details['number']}")
    print()

    other = {"Asha": {"number": "00000", "city": "Goa"}, "Zoya": {"number": "11111", "city": "Goa"}}
    merged = pb.merge(book, other)
    print("Merged size:", len(merged), "| Asha is now in", merged["Asha"]["city"])


if __name__ == "__main__":
    main()
