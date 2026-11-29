# 39 · Command-Line Task Tracker

**Phase 05 · Real-World Python** &nbsp;|&nbsp; **Level:** Intermediate &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: `argparse` (positional and optional arguments, `type=`, `choices`, `nargs`, `action="append"` and `"count"`, subcommands, mutually exclusive options), exit codes, `logging` (levels, handlers, formatters, `-v` and `-q`), `contextlib.redirect_stdout`, a tool whose `main()` returns a number instead of calling `exit`.

---

## The problem

Most useful tools are used from a terminal: `git commit -m "x"`, `pip install requests`, `pytest -v`. A command-line tool reads its **arguments**, does its work, prints results, and tells the shell whether it worked using an **exit code** (0 means success). Writing the argument handling by hand is long and always misses cases, so Python has `argparse`, which also writes the `--help` text for you.

The Command-Line Task Tracker has six commands (`add`, `list`, `done`, `remove`, `show`, `stats`), options such as `--priority high` and `--due 2026-03-10`, and a task file that survives between runs. It uses `logging` for messages about what the tool is doing, and `-v`, `-vv` and `-q` to say how much of that you want. The whole program is one function, `main(argv)`, that returns an exit code, so a test can run a complete command line in a few milliseconds.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-39.svg"><img alt="Flow of Program 39, Command-Line Task Tracker, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-39.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A restaurant order pad: the waiter writes a short, fixed pattern (command, options, items), the kitchen checks it makes sense, and the answer comes back with a number the manager can read at a glance: 0 for served, 1 for out of stock, 2 for a badly written order. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | argparse exits via SystemExit by default; overriding ArgumentParser.error turns usage errors into an exception, so main can return a code and be tested. Logger names form a hierarchy, so a handler on "tracker" serves "tracker.tasks" too. contextlib.redirect_stdout swaps sys.stdout, which is why streams are looked up at call time, not as default arguments. |

<details>
<summary>Text version of the flow</summary>

1. **A command line** (input): A list of words such as add "Write report" --priority high. (`main.py`)
2. **Parse the words** (work): argparse picks the subcommand, converts each value with its type= function and applies defaults. (`cli.py`)
3. **Check and set the volume** (check): Wrong usage raises UsageError; -v, -vv and -q choose what logging shows. (`cli.py`)
4. **Run the command** (store): The task file is loaded, changed and saved by writing a temporary file and swapping it in. (`tasks.py`)
5. **Print, log, return a code** (result): Results go to standard output, messages to standard error, and main returns 0, 1 or 2. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Runs a script of command lines and shows what each one printed and returned. |
| 2 | [`src/tracker/cli.py`](src/tracker/cli.py) | Read `build_parser` first, then the `cmd_` functions, then `main`. |
| 3 | [`src/tracker/tasks.py`](src/tracker/tasks.py) | The task, the priority list and the file they are kept in. |
| 4 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 5 | [`tests/test_tracker.py`](tests/test_tracker.py) | Every command, every kind of wrong usage, and the logging levels. |

## Run it

You need Python 3.12 or newer. Check with `python3 --version` (on Windows, `py --version`).

```bash
./run.sh              # run the program
./run.sh --check      # run it, then compare with expected-output.txt
./run.sh --test        # run the unit tests
```

Without the script, it is one command:

```bash
python3 src/main.py
```

On Windows without Git Bash, use `py src\main.py`.

Expected output:

```text
1. Adding tasks
$ tracker add Buy milk
  Added task 1: Buy milk
$ tracker add "Write report" --priority high --due 2026-03-10 -t work -t urgent
  Added task 2: Write report
$ tracker add "Call the bank" --due 2026-02-20
  Added task 3: Call the bank
  [stderr] WARNING: due date 2026-02-20 is already in the past
$ tracker add "Plan trip" -p low -d 2026-04-01 --tag fun
  Added task 4: Plan trip

2. Listing
$ tracker list
    1 [ ] medium -          Buy milk
    2 [ ] high   2026-03-10 Write report #work #urgent
    3 [ ] medium 2026-02-20 Call the bank  OVERDUE
    4 [ ] low    2026-04-01 Plan trip #fun
$ tracker list --sort due
    3 [ ] medium 2026-02-20 Call the bank  OVERDUE
    2 [ ] high   2026-03-10 Write report #work #urgent
    4 [ ] low    2026-04-01 Plan trip #fun
    1 [ ] medium -          Buy milk
$ tracker list --sort priority
    2 [ ] high   2026-03-10 Write report #work #urgent
    1 [ ] medium -          Buy milk
    3 [ ] medium 2026-02-20 Call the bank  OVERDUE
    4 [ ] low    2026-04-01 Plan trip #fun
$ tracker list --tag work
    2 [ ] high   2026-03-10 Write report #work #urgent
$ tracker list --overdue
    3 [ ] medium 2026-02-20 Call the bank  OVERDUE

3. Finishing tasks
$ tracker done 1
  Task 1 marked done
$ tracker done 1
  Task 1 was already done
$ tracker list
    2 [ ] high   2026-03-10 Write report #work #urgent
    3 [ ] medium 2026-02-20 Call the bank  OVERDUE
    4 [ ] low    2026-04-01 Plan trip #fun
$ tracker list --status all
    1 [x] medium -          Buy milk
    2 [ ] high   2026-03-10 Write report #work #urgent
    3 [ ] medium 2026-02-20 Call the bank  OVERDUE
    4 [ ] low    2026-04-01 Plan trip #fun
$ tracker list --status done
    1 [x] medium -          Buy milk

4. One task, and the totals
$ tracker show 2
  Task 2: Write report
    status   : open
    priority : high
    due      : 2026-03-10
    created  : 2026-03-02
    tags     : work, urgent
$ tracker stats
  Tasks: 4 (3 open, 1 done)
  Overdue: 1
  Open by priority: high 1, medium 1, low 1

5. Removing (ids are never reused)
$ tracker remove 4
  Removed task 4: Plan trip
$ tracker add "Another one"
  Added task 5: Another one
$ tracker list --status all
    1 [x] medium -          Buy milk
    2 [ ] high   2026-03-10 Write report #work #urgent
    3 [ ] medium 2026-02-20 Call the bank  OVERDUE
    5 [ ] medium -          Another one

6. Wrong usage gives exit code 2
$ tracker
  [stderr] tracker: error: ...
  (exit code 2)
$ tracker frobnicate
  [stderr] tracker: error: ...
  (exit code 2)
$ tracker add
  [stderr] tracker: error: ...
  (exit code 2)
$ tracker add ""
  [stderr] tracker: error: ...
  (exit code 2)
$ tracker add Thing --priority urgent
  [stderr] tracker: error: ...
  (exit code 2)
$ tracker add Thing --due 2026-13-01
  [stderr] tracker: error: ...
  (exit code 2)
$ tracker done abc
  [stderr] tracker: error: ...
  (exit code 2)
$ tracker done 0
  [stderr] tracker: error: ...
  (exit code 2)
$ tracker -v -q list
  [stderr] tracker: error: ...
  (exit code 2)

7. A task that is not there gives exit code 1
$ tracker done 99
  [stderr] error: no task with id 99
  (exit code 1)
$ tracker show 99
  [stderr] error: no task with id 99
  (exit code 1)

8. How much the tool says
$ tracker -v done 3
  Task 3 marked done
  [stderr] INFO: saved 4 task(s)
  [stderr] INFO: task 3 marked done
$ tracker -vv list --tag work
    2 [ ] high   2026-03-10 Write report #work #urgent
  [stderr] DEBUG: loaded 4 task(s)
$ tracker add "Old news" --due 2026-01-01
  Added task 6: Old news
  [stderr] WARNING: due date 2026-01-01 is already in the past
$ tracker -q add "Old news again" --due 2026-01-01
  Added task 7: Old news again

9. --version and --help
   --version: 0 'tracker 1.0'
   --help   : 0 | first word: usage:

10. A damaged file
$ tracker list
  [stderr] error: the tasks file is damaged or unreadable
  (exit code 1)
$ tracker list
  No tasks.
```

## What happens when you run it

1. `main.py` does not start a real terminal. It calls `cli.main([...])` with a list of words, a fixed date, and two `StringIO` objects standing in for the screen. That makes every run identical and lets it print what each command **wrote** and **returned**.
2. `build_parser()` describes the whole command line: global options (`--file`, `-v`, `-q`, `--version`), then one **subcommand** for each of `add`, `list`, `done`, `remove`, `show` and `stats`. Each subcommand names its own arguments and ends with `set_defaults(func=...)`, so after parsing, `args.func` is the function to call.
3. `parse_args` turns the words into an `args` object. `add Buy milk` works without quotes because the title uses `nargs="+"` (one or more words). `-t work -t urgent` collects a list because of `action="append"`. `-vv` gives `verbose = 2` because of `action="count"`.
4. A value is converted by its `type=` function. `parse_date("2026-13-01")` raises `ArgumentTypeError`, and argparse reports it as a usage error. Our parser subclass overrides `error()` so it **raises** `UsageError` instead of printing and exiting, and `main` turns that into `return 2`.
5. `setup_logging` chooses the level: no flag is `WARNING`, `-v` is `INFO`, `-vv` is `DEBUG`, `-q` is `ERROR`. `logging` messages go to the error stream, and normal results go to the output stream, so a script can use the output and still see the messages.
6. The command runs. A task that does not exist raises `TaskNotFound`, and `main` returns **1**. A command line that was wrong returns **2**. Success returns **0**.
7. `main` wraps everything in `contextlib.redirect_stdout` and `redirect_stderr`, so even `print` inside the commands, and argparse's own `--help` text, land in the streams you passed in.
8. `TaskStore.save` writes `tasks.json.tmp` and then swaps it in with `os.replace`, the same idea as `safe_write` in Program 31.

## The three exit codes

| Code | Meaning | Example |
|---|---|---|
| 0 | It worked | `tracker list` |
| 1 | The command line was fine, but the work could not be done | `tracker done 99`, or a damaged file |
| 2 | The command line itself was wrong | `tracker add --priority urgent` |

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `ArgumentParser(prog="tracker")` | The parser. `prog` is the name shown in usage messages. |
| `add_argument("title", nargs="+")` | A positional argument taking one or more words. |
| `add_argument("-p", "--priority", ...)` | An option with a short and a long name. |
| `choices=[...]` | Only these values are allowed. |
| `type=function` | Convert the text, or raise `ArgumentTypeError`. |
| `default=` | The value when the option is not given. |
| `action="store_true"` | A flag: `True` if present. |
| `action="append"` | Each use adds to a list. |
| `action="count"` | Counts how many times it is given (`-vv` is 2). |
| `add_mutually_exclusive_group()` | At most one of the options inside may be used. |
| `add_subparsers(dest="command", required=True)` | Subcommands, one of which must be chosen. |
| `set_defaults(func=cmd_add)` | Attach the function to call to that subcommand. |
| `%(prog)s`, `%(default)s` | Filled in by argparse in help and version text. |
| `SystemExit(code)` | What `exit()` raises. Catch it to get the code. |
| `logging.getLogger("tracker.tasks")` | A named logger. Dots make a family. |
| `log.info("saved %d task(s)", n)` | Log with lazy formatting: the text is built only if the message is shown. |
| `Handler`, `Formatter` | Where messages go, and how each line looks. |
| `logger.propagate = False` | Do not pass messages up to the parent logger as well. |
| `contextlib.redirect_stdout(f)` | Send `print` output to `f` inside the block. |

## What changes if you change the code

| Change | What happens |
|---|---|
| Remove the `error()` override | A wrong command line calls `sys.exit(2)`, and tests need to catch `SystemExit` everywhere. |
| Use `out=sys.stdout` as a default argument | It is fixed when the function is defined, so redirected output is missed. |
| Remove `logger.handlers.clear()` | Each run adds another handler, and every message is printed once more. |
| Remove `type=task_id` | `done abc` reaches the store as text and fails far from the cause. |
| Return `0` from the `TaskNotFound` branch | A script cannot tell success from failure. |

## Common mistakes

| Mistake | What you see |
|---|---|
| A required argument missing | `error: the following arguments are required: name`, exit code 2 |
| No `type=` on a number option | The value is text: `"10" < "9"` is `True` |
| `print` for diagnostics | Messages mixed into the output a script reads |
| `basicConfig` after the first log call | Silently ignored |
| `sys.exit()` deep inside a function | Hard to test and hard to reuse |
| Forgetting that argv has no program name | `parse_args(sys.argv)` treats the script name as a command |

## Tests

42 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `AddTest` | Numbering, stored options, defaults, saving between runs, seven wrong command lines, our own date message and the past-due warning. |
| `ListTest` | Default list, exact line format, sorting, filters, status, overdue and empty results. |
| `OtherCommandsTest` | Done, remove, ids never reused, missing and bad ids, show and stats. |
| `GlobalOptionsTest` | `--version`, help, no command, `-v` with `-q`, logging levels, fresh logging each run, streams looked up late. |
| `StoreTest` | Five kinds of damaged file, no leftover temporary file and round trips. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 3, 5, with 5 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (42 tests) and `./run.sh --solutions` passes (5 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 40, the Shippable Package, closes Phase 5 by turning a project into an installable package with `pyproject.toml`.
