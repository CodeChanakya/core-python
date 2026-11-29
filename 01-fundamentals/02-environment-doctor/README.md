# 02 · Environment Doctor

**Phase 01 · Fundamentals** &nbsp;|&nbsp; **Level:** Beginner &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: installing Python, `sys.version_info`, modules and `import`, `pip`, `venv`, a small result record, checking that a tool is ready.

---

## The problem

Half of all "my code does not work" questions are really "my Python is not set up". The wrong version, no `pip`, a missing `venv` module: each one shows up later as a confusing error.

The Environment Doctor runs three small checks and says in plain words what is wrong and what to do about it. It is also your first look at the standard library, because the checks are made of `sys` and `importlib`.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-02.svg"><img alt="Flow of Program 02, Environment Doctor, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-02.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A mechanic with a checklist: look at three things, tick or cross each one, and say what to fix. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | Dependencies (version_info, find_spec) are parameters, so tests simulate other machines without touching the real one. Version tuples compare element by element. |

<details>
<summary>Text version of the flow</summary>

1. **Ask Python about itself** (input): sys.version_info gives the version. importlib looks up modules by name. (`main.py`)
2. **Check the version** (check): The version is compared as a pair of numbers against (3, 12). (`env_doctor.py`)
3. **Check pip and venv** (check): find_spec asks whether each module can be imported, without running it. (`env_doctor.py`)
4. **Carry each result in a Check** (store): A namedtuple holds the name, the verdict and the advice together. (`env_doctor.py`)
5. **A report and an exit status** (result): Ticks and crosses, advice under each cross, and exit code 0 or 1. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Prints the report. Short. |
| 2 | [`src/env_doctor.py`](src/env_doctor.py) | The three checks, and the small record each one returns. |
| 3 | [`expected-output.txt`](expected-output.txt) | What a healthy installation prints. |
| 4 | [`tests/test_env_doctor.py`](tests/test_env_doctor.py) | How a check is tested on a machine that is not yours: with a fake version. |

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
[ok  ] Python 3.12 or newer
[ok  ] The pip module is available
[ok  ] The venv module is available
All 3 checks passed. Python is ready.
```

## What happens when you run it

1. `main.py` asks `run_checks()` for the list of results. With no arguments, the checks use the real `sys.version_info` and the real module finder.
2. `check_version` slices the version to `(major, minor)` and compares it with `MINIMUM` as a tuple. Tuples compare from the left, so `(3, 13) > (3, 12)`.
3. `check_module` asks `importlib.util.find_spec(name)`. It returns `None` if no such module can be imported. It does not import it, so the check has no side effects.
4. `format_report` builds the lines, and `main.py` prints them and sets the exit status.

### Installing Python

| System | Easiest way |
|---|---|
| Windows | Download the installer from python.org and tick **Add python.exe to PATH**. Then use `py` or `python` in a new terminal. |
| macOS | Download from python.org, or `brew install python`. Use `python3`. |
| Linux | Usually installed. Install `python3-venv` and `python3-pip` if a package manager says they are separate. |

After installing, open a *new* terminal, because an old one has the old path. Then run this program.

## Every symbol, one by one

```python
Check = namedtuple("Check", ["name", "ok", "advice"])
```

| Piece | Meaning |
|---|---|
| `namedtuple` | Makes a small record type, here called `Check`. |
| `["name", "ok", "advice"]` | The three fields. A check is made as `Check("...", True, "")` and read as `check.ok`. |

```python
if tuple(version_info[:2]) >= minimum:
```

| Piece | Meaning |
|---|---|
| `version_info[:2]` | The first two items: major and minor. `[:2]` is a *slice*, explained in Program 8. |
| `tuple(...)` | Makes sure it is a plain tuple, so the comparison works for a test's own tuples too. |
| `>=` | Compares item by item from the left. |

```python
def check_module(name, advice, find_spec=importlib.util.find_spec):
```

| Piece | Meaning |
|---|---|
| `def` | Starts a function definition. |
| `find_spec=importlib.util.find_spec` | A *default value*. If the caller gives nothing, the real one is used. Tests give a fake one. |

## What changes if you change the code

| Change | What happens |
|---|---|
| `MINIMUM = (3, 99)` | The first check fails and says `You have 3.13`, or whichever version you run. |
| Add `check_module("requests", "pip install requests")` to `run_checks` | A fourth line, and a FAIL if `requests` is not installed. The test for "All 3 checks" then fails. That is the test doing its job. |
| Remove `sys.exit(...)` from `main.py` | The report looks the same, but the exit status is always 0, even when a check failed. |

## Common mistakes

| Mistake | What you see |
|---|---|
| `python` points to Python 2 or to nothing | `command not found`, or a version below 3. Use `python3`, or `py` on Windows. |
| Several Pythons installed | `pip` installs for a different one than `python3` runs. Use `python3 -m pip install ...`. |
| A new install, an old terminal | Same old version. Open a new terminal. |
| Comparing `"3.9" > "3.12"` | `True`, which is wrong. See `broken/old_python.py`. |

## Tests

11 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `VersionTest` | The minimum passes, newer passes, older fails with advice, and versions are compared as numbers, not text. |
| `ModuleTest` | Found and missing modules, the advice that goes with a miss, and two real lookups. |
| `ReportTest` | The healthy report, an unhealthy one with its advice under each failure, and the count when one check fails. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 4, 5, with 5 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (11 tests) and `./run.sh --solutions` passes (5 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 3, the Welcome Banner Builder, is your first program with a function and a script that can also be imported.
