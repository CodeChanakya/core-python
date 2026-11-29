import itertools

pairs = itertools.pairwise("abcd")
print("first pass :", list(pairs))
print("second pass:", list(pairs))
print("The iterator was used up by the first pass.")
