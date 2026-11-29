import re

text = "order shipped"
found = re.search(r"\d+", text)
print("search result:", found)
print(found.group())
