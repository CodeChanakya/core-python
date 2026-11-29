"""Worked answers to exercises 2, 4 and 5."""
from pathlib import Path


def count_words(path):
    """Exercise 2: the number of words in a text file."""
    with open(path, encoding="utf-8") as file:
        return sum(len(line.split()) for line in file)


def copy_without_blank_lines(source, target):
    """Exercise 4: copy a text file, leaving out lines that are empty or only spaces. Returns lines written."""
    written = 0
    with open(source, encoding="utf-8") as src, open(target, "w", encoding="utf-8") as dst:
        for line in src:
            if line.strip():
                dst.write(line)
                written += 1
    return written


def last_lines(path, count):
    """Exercise 5: the last `count` lines of a file, without their line endings."""
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    return lines[-count:] if count > 0 else []
