"""Runs every question on one small text."""
import analyzer as a

TEXT = ("The cat sat on the mat. The cat saw a dog, and the dog saw the cat. "
        "A dog is a friend. The mat is warm, and the cat is happy.")


def main():
    print("Text:", TEXT)
    print()

    print("1. The most common words (stop words skipped)")
    for entry in a.most_common(TEXT, 4):
        print(f"   {entry.word:6} {entry.count}  {'#' * entry.count}")
    print("   with stop words:", [tuple(e) for e in a.most_common(TEXT, 3, skip_stop_words=False)])
    print()

    print("2. Counting by hand gives the same numbers")
    by_hand = a.count_by_hand(TEXT)
    print("   cat:", by_hand["cat"], "| dog:", by_hand["dog"], "| missing word:", by_hand.get("zebra", 0))
    print()

    print("3. Grouping")
    print("   by first letter:", a.group_by_first_letter(TEXT))
    print("   by length      :", a.group_by_length(TEXT))
    print()

    print("4. Pairs of neighbouring words")
    for pair, count in a.word_pairs(TEXT)[:4]:
        print(f"   {pair:10} {count}")
    print()

    print("5. Slices of the stream")
    print("   first 3:", a.first_words(TEXT))
    print("   last 3 :", a.last_words(TEXT))
    print("   unique in order:", a.unique_in_order(TEXT))
    print()

    print("6. Two texts together")
    print("   shared words:", a.common_between(TEXT, "The dog and the cat are friends"))
    print("   zip_longest :", a.compare_lengths("one two three", "four five"))
    print("   combinations:", a.all_pairs_of(["red", "green", "blue", "pink"]))
    print()

    print("7. More tools")
    print("   flatten_sentences:", len(a.flatten_sentences(TEXT)), "words in 3 sentences")
    print("   top 3 letters    :", a.letter_histogram(TEXT)[:3])
    print("   running counts   :", a.running_counts("one two three four"))


if __name__ == "__main__":
    main()
