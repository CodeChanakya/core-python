"""A phone book held in a dictionary: name -> contact details."""


def new_book():
    """An empty phone book."""
    return {}


def add_contact(book, name, number, city="Unknown"):
    """Add a contact. Refuses a name that is already there, so nobody is overwritten by accident."""
    if name in book:                           # `in` on a dict tests the keys
        raise KeyError(f"{name} is already in the phone book")
    book[name] = {"number": number, "city": city}


def find(book, name):
    """The number for a name, or None. get() never raises for a missing key."""
    contact = book.get(name)
    if contact is None:
        return None
    return contact["number"]


def update_number(book, name, number):
    """Change a number. Raises KeyError if the name is not in the book."""
    book[name]["number"] = number              # book[name] raises KeyError when missing


def rename(book, old, new):
    """Move a contact to a new name. pop() removes the old key and hands back its value."""
    if new in book:
        raise KeyError(f"{new} is already in the phone book")
    book[new] = book.pop(old)


def remove(book, name):
    """Delete a contact and return what was stored, or None when it was not there."""
    return book.pop(name, None)                # the second argument is the default


def search(book, text):
    """Names that contain `text`, ignoring case, in alphabetical order."""
    text = text.lower()
    return sorted(name for name in book if text in name.lower())


def by_city(book):
    """Group names by city: {'Pune': ['Asha', 'Dev'], ...} with each list sorted."""
    groups = {}
    for name, details in book.items():
        groups.setdefault(details["city"], []).append(name)   # setdefault creates the list the first time
    for names in groups.values():
        names.sort()
    return groups


def letter_counts(book):
    """How many contacts start with each letter."""
    counts = {}
    for name in book:
        letter = name[0].upper()
        counts[letter] = counts.get(letter, 0) + 1
    return counts


def merge(first, second):
    """A new book with every contact from both. On a clash the second book wins."""
    return {**first, **second}                 # ** unpacks a dict into another


def numbers_only(book):
    """{name: number} without the other details."""
    return {name: details["number"] for name, details in book.items()}   # a dict comprehension
