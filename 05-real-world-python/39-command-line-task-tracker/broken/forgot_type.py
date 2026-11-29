import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--count")                   # no type=int, so the value stays text
args = parser.parse_args(["--count", "10"])

print("count is", repr(args.count))
print("is 10 smaller than 9?", args.count < "9")
print(args.count + 1)
