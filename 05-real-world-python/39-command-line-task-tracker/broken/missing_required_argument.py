import argparse

parser = argparse.ArgumentParser(prog="greet")
parser.add_argument("name")

try:
    parser.parse_args([])
except SystemExit as stop:
    print("argparse ended the program with exit code", stop.code, flush=True)
