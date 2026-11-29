import itertools

words = ["bb", "a", "cc", "b"]
for length, group in itertools.groupby(words, key=len):
    print(length, list(group))
print("Expected two groups (lengths 1 and 2), but there are four.")
