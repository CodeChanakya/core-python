"""Worked answers to exercises 2, 3 and 5."""
import argparse
import logging


def percent(text):
    """Exercise 2: an argparse type that accepts a whole number from 0 to 100."""
    try:
        value = int(text)
    except ValueError:
        raise argparse.ArgumentTypeError(f"{text!r} is not a whole number") from None
    if not 0 <= value <= 100:
        raise argparse.ArgumentTypeError("a percentage is from 0 to 100")
    return value


def make_parser():
    parser = argparse.ArgumentParser(prog="discount")
    parser.add_argument("price", type=float)
    parser.add_argument("--percent", type=percent, default=0)
    return parser


def level_for(verbosity, quiet):
    """Exercise 3: the logging level for -v flags. -q wins; no flag is WARNING; -v is INFO; -vv or more is DEBUG."""
    if quiet:
        return logging.ERROR
    return {0: logging.WARNING, 1: logging.INFO}.get(verbosity, logging.DEBUG)


class ListHandler(logging.Handler):
    """Exercise 5: a handler that keeps messages in a list instead of printing them."""

    def __init__(self):
        super().__init__()
        self.messages = []

    def emit(self, record):
        self.messages.append(f"{record.levelname}: {record.getMessage()}")
