class Resource:
    def __enter__(self):
        return self

    def __exit__(self, error_type, error, traceback):
        print("cleaning up")
        return True                  # tells Python: "I handled the error"

with Resource():
    total = 10 / 0
print("The program carried on, and total is", "never set")
