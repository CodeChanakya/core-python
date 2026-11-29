import re

address = "10x0y0z7"
print("pattern 10.0.0.7 matches", repr(address), ":", bool(re.search(r"10.0.0.7", address)))
print("pattern 10\\.0\\.0\\.7 matches", repr(address), ":", bool(re.search(r"10\.0\.0\.7", address)))
print("An unescaped dot means any character, not only a dot.")
