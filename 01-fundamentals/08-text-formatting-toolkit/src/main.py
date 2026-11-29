"""A tour of strings, then the six tools at work."""
from text_tools import clean_name, format_receipt, is_palindrome, mask_email, slugify, word_count


def slicing_tour():
    word = "Python"
    print(f"word = {word!r}")
    print(f"  word[0]    = {word[0]!r}      the first character")
    print(f"  word[-1]   = {word[-1]!r}      the last character")
    print(f"  word[1:4]  = {word[1:4]!r}   from 1 up to, but not including, 4")
    print(f"  word[:2]   = {word[:2]!r}     the first two")
    print(f"  word[2:]   = {word[2:]!r}   everything from 2")
    print(f"  word[::2]  = {word[::2]!r}    every second character")
    print(f"  word[::-1] = {word[::-1]!r}  reversed")
    print(f"  len(word)  = {len(word)}")


def methods_tour():
    text = "  Learn Python, one line at a time.  "
    print(f"text = {text!r}")
    print(f"  strip()           {text.strip()!r}")
    print(f"  lower()           {text.strip().lower()!r}")
    print(f"  replace('one', '1') {text.strip().replace('one', '1')!r}")
    print(f"  split(',')        {text.strip().split(',')}")
    print(f"  startswith('Learn') {text.strip().startswith('Learn')}")
    print(f"  find('Python')    {text.find('Python')}")
    print(f"  '-'.join(['a', 'b', 'c']) = {'-'.join(['a', 'b', 'c'])!r}")
    print(f"  'ab' * 3, 'a' + 'b'       = {'ab' * 3!r}, {'a' + 'b'!r}")


def main():
    slicing_tour()
    print()
    methods_tour()

    print()
    print("Slugs:")
    for title in ("Hello, World!", "  Python 3.12: What's New?  ", "Already-a-slug"):
        print(f"  {title!r:<32} -> {slugify(title)!r}")

    print()
    print("Masked emails:")
    for email in ("priya.nair@example.com", "a@b.in", "not-an-email"):
        print(f"  {email:<24} -> {mask_email(email)}")

    print()
    print("Names:")
    for name in ("  aSHA   verma ", "they're", "MARY ANN smith"):
        print(f"  {name!r:<22} -> {clean_name(name)!r}")
    quote_name = "they're"
    print(f"  for comparison, {quote_name!r}.title() -> {quote_name.title()!r}")

    print()
    print("Words and palindromes:")
    spaced = "  one  two\tthree\nfour "
    print(f"  word_count({spaced!r}) = {word_count(spaced)}")
    for phrase in ("A man, a plan, a canal: Panama", "Python"):
        print(f"  is_palindrome({phrase!r}) = {is_palindrome(phrase)}")

    print()
    print("A receipt:")
    items = [("Notebook", 3, 4_500), ("Pen", 10, 1_250), ("Desk lamp", 1, 129_900)]
    for line in format_receipt(items):
        print(" ", line)


if __name__ == "__main__":
    main()
