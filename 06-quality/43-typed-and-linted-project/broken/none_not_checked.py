def find_owner(owners, name):
    return owners.get(name)          # returns None when the name is missing


owners = {"ana": "Ana Rao"}
print("a known name  :", find_owner(owners, "ana").upper())
try:
    print("an unknown one:", find_owner(owners, "bo").upper())
except AttributeError as error:
    print("AttributeError:", error)
print("With hints (-> str | None) mypy reports [union-attr] on that line before the program runs.")
