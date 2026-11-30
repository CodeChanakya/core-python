"""Count the words in every .txt file of a folder, using several processes.

    python3 src/pardata/cli.py FOLDER --top 10 --processes 4
"""
import argparse
import os
import sys
from pathlib import Path

from .mapreduce import make_pool, parallel_word_count, top


def read_texts(folder):
    """The text of every .txt file in the folder, in file-name order."""
    return [path.read_text(encoding="utf-8", errors="replace") for path in sorted(Path(folder).glob("*.txt"))]


def main(argv=None):
    parser = argparse.ArgumentParser(prog="wordcount", description="Count words in the .txt files of a folder.")
    parser.add_argument("folder", help="the folder to read")
    parser.add_argument("-n", "--top", type=int, default=10, help="how many words to show (default 10)")
    parser.add_argument("-p", "--processes", type=int, default=min(4, os.cpu_count() or 1),
                        help="how many processes to use")
    args = parser.parse_args(argv)
    if not Path(args.folder).is_dir():
        print(f"error: {args.folder} is not a folder", file=sys.stderr)
        return 2
    if args.processes < 1 or args.top < 1:
        print("error: --processes and --top must be at least 1", file=sys.stderr)
        return 2
    texts = read_texts(args.folder)
    if not texts:
        print("no .txt files found", file=sys.stderr)
        return 1
    with make_pool(args.processes) as pool:
        counts = parallel_word_count(texts, pool, chunk_size=max(1, len(texts) // (args.processes * 2)))
    print(f"{len(texts)} files, {sum(counts.values())} words, {len(counts)} different")
    for word, number in top(counts, args.top):
        print(f"{word:<12}{number:>7}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
