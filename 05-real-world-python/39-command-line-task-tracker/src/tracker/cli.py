"""The command line: arguments in, an exit code out."""
import argparse
import contextlib
import logging
import sys
from datetime import date, datetime

from .tasks import Priority, StoreError, TaskNotFound, TaskStore

VERSION = "1.0"


class UsageError(Exception):
    """The command line was wrong. The exit code for this is 2."""


class _Parser(argparse.ArgumentParser):
    def error(self, message):
        """By default argparse prints and calls sys.exit(2). Raising instead lets main() return the code."""
        raise UsageError(message)


# ---- argument types: each turns text into a value, or explains what is wrong --------------------

def parse_date(text):
    try:
        return datetime.strptime(text, "%Y-%m-%d").date()
    except ValueError:
        raise argparse.ArgumentTypeError(f"{text!r} is not a date (use YYYY-MM-DD)") from None


def task_id(text):
    try:
        number = int(text)
    except ValueError:
        raise argparse.ArgumentTypeError(f"{text!r} is not a whole number") from None
    if number < 1:
        raise argparse.ArgumentTypeError("ids start at 1")
    return number


# ---- the commands: each gets the parsed arguments, the store and today's date ------------------

def cmd_add(args, store, today):
    title = " ".join(args.title).strip()
    if not title:
        raise UsageError("the title cannot be empty")
    if args.due is not None and args.due < today:
        logging.getLogger("tracker.cli").warning("due date %s is already in the past", args.due)
    task = store.add(title, Priority(args.priority), args.due, args.tags, today)
    print(f"Added task {task.id}: {task.title}")
    return 0


def describe(task, today):
    due = task.due.isoformat() if task.due else "-"
    tags = "".join(f" #{tag}" for tag in task.tags)
    late = "  OVERDUE" if task.is_overdue(today) else ""
    return f"{task.id:>3} [{'x' if task.done else ' '}] {task.priority.value:<6} {due:<10} {task.title}{tags}{late}"


def cmd_list(args, store, today):
    tasks = store.select(args.status, args.tag, args.priority, args.overdue, args.sort, today)
    if not tasks:
        print("No tasks.")
    for task in tasks:
        print(describe(task, today))
    return 0


def cmd_done(args, store, today):
    changed = store.mark_done(args.id)
    print(f"Task {args.id} marked done" if changed else f"Task {args.id} was already done")
    return 0


def cmd_remove(args, store, today):
    task = store.remove(args.id)
    print(f"Removed task {task.id}: {task.title}")
    return 0


def cmd_show(args, store, today):
    task = store.get(args.id)
    print(f"Task {task.id}: {task.title}")
    print(f"  status   : {'done' if task.done else 'open'}")
    print(f"  priority : {task.priority.value}")
    print(f"  due      : {task.due or 'not set'}" + ("  (overdue)" if task.is_overdue(today) else ""))
    print(f"  created  : {task.created}")
    print(f"  tags     : {', '.join(task.tags) or 'none'}")
    return 0


def cmd_stats(args, store, today):
    tasks = store.tasks
    open_tasks = [t for t in tasks if not t.done]
    print(f"Tasks: {len(tasks)} ({len(open_tasks)} open, {len(tasks) - len(open_tasks)} done)")
    print(f"Overdue: {sum(t.is_overdue(today) for t in tasks)}")
    by_priority = ", ".join(f"{p.value} {sum(t.priority is p for t in open_tasks)}"
                            for p in sorted(Priority, key=lambda p: p.rank))
    print(f"Open by priority: {by_priority}")
    return 0


# ---- the parser ---------------------------------------------------------------------------------

def build_parser():
    parser = _Parser(prog="tracker", description="A small task tracker.")
    parser.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    parser.add_argument("--file", default="tasks.json", help="where the tasks are kept (default: %(default)s)")
    noise = parser.add_mutually_exclusive_group()          # at most one of these two may be given
    noise.add_argument("-v", "--verbose", action="count", default=0, help="more messages (-v, -vv)")
    noise.add_argument("-q", "--quiet", action="store_true", help="only report errors")

    commands = parser.add_subparsers(dest="command", required=True, metavar="command")

    add = commands.add_parser("add", help="add a task")
    add.add_argument("title", nargs="+", help="the task (several words are fine without quotes)")
    add.add_argument("-p", "--priority", choices=[p.value for p in Priority], default="medium")
    add.add_argument("-d", "--due", type=parse_date, metavar="YYYY-MM-DD")
    add.add_argument("-t", "--tag", action="append", default=[], dest="tags", help="repeat for several tags")
    add.set_defaults(func=cmd_add)

    show_list = commands.add_parser("list", help="show tasks")
    show_list.add_argument("--status", choices=["open", "done", "all"], default="open")
    show_list.add_argument("--tag")
    show_list.add_argument("--priority", choices=[p.value for p in Priority])
    show_list.add_argument("--sort", choices=["id", "due", "priority"], default="id")
    show_list.add_argument("--overdue", action="store_true", help="only open tasks that are past their due date")
    show_list.set_defaults(func=cmd_list)

    for name, helptext, function in [("done", "mark a task as done", cmd_done),
                                     ("remove", "delete a task", cmd_remove),
                                     ("show", "show one task in detail", cmd_show)]:
        one = commands.add_parser(name, help=helptext)
        one.add_argument("id", type=task_id)
        one.set_defaults(func=function)

    commands.add_parser("stats", help="counts of open, done and overdue tasks").set_defaults(func=cmd_stats)
    return parser


def setup_logging(verbose, quiet, stream):
    """-q shows errors only, no flag shows warnings, -v adds information, -vv adds fine detail."""
    if quiet:
        level = logging.ERROR
    elif verbose == 0:
        level = logging.WARNING
    elif verbose == 1:
        level = logging.INFO
    else:
        level = logging.DEBUG
    logger = logging.getLogger("tracker")
    logger.handlers.clear()                                # main() can run many times in one process
    handler = logging.StreamHandler(stream)
    handler.setFormatter(logging.Formatter("%(levelname)s: %(message)s"))
    logger.addHandler(handler)
    logger.setLevel(level)
    logger.propagate = False                               # do not also send messages to the root logger


def main(argv=None, today=None, out=None, err=None):
    """Run one command line and return its exit code: 0 worked, 1 the task or file was the problem, 2 bad usage.

    Nothing here calls sys.exit, and the streams and today's date can be passed in. That is what
    lets a test run a whole command line and look at exactly what it printed."""
    out = sys.stdout if out is None else out               # looked up now, not when the function was defined
    err = sys.stderr if err is None else err
    today = date.today() if today is None else today
    parser = build_parser()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            args = parser.parse_args(argv)
            setup_logging(args.verbose, args.quiet, err)
            return args.func(args, TaskStore(args.file), today)
        except SystemExit as stop:                         # --help and --version finish the parse themselves
            return stop.code if isinstance(stop.code, int) else 0
        except UsageError as error:
            print(f"tracker: error: {error}", file=err)
            return 2
        except (StoreError, TaskNotFound) as error:
            print(f"error: {error}", file=err)
            return 1


if __name__ == "__main__":
    sys.exit(main())
