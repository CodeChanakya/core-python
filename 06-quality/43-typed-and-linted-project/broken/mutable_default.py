def add_item(item, bucket=[]):
    bucket.append(item)
    return bucket


print("first call :", add_item("pen"))
print("second call:", add_item("book"), "<- the pen is still there")
print("ruff reports B006 on the def line: the default list is created once and shared by every call.")
