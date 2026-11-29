class Resource:
    def __enter__(self):
        return self

with Resource():
    print("working")
