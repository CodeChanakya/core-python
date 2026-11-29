# This loop never ends, because nothing inside it can make the condition false.
# It stops itself after 5 turns so that it is safe to run.
count = 0
balance = 1000
while balance > 0:
    count += 1
    print("Turn", count, "balance", balance)
    if count == 5:
        print("(stopping here: a real program would run for ever)")
        break
