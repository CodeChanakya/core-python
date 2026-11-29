"""The command that `pip install` puts on the path: wordtools."""
import argparse
import sys

from . import __version__
from .core import count_words


def main(argv=None):
    parser = argparse.ArgumentParser(prog="wordtools", description="Count the words in some text.")
    parser.add_argument("text", nargs="+", help="the text to count")
    parser.add_argument("-n", "--top", type=int, default=3, help="how many words to show (default: 3)")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    args = parser.parse_args(argv)
    for word, count in count_words(" ".join(args.text))[: args.top]:
        print(f"{word} {count}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
