book = {"Asha": 1, "Bilal": 2, "Chitra": 3}
for name in book:
    if book[name] == 2:
        del book[name]
print(book)
