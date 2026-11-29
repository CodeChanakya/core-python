def squares(limit):
    for n in range(1, limit + 1):
        yield n * n

stream = squares(4)
print("Total:", sum(stream))
print("Largest:", max(stream, default="nothing left"))
