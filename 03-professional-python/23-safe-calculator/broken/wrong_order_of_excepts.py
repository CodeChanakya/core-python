try:
    print(10 / 0)
except Exception:
    print("Some error happened")
except ZeroDivisionError:
    print("You divided by zero")
