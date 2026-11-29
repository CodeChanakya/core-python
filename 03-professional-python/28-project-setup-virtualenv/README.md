# 28 · Project Setup with Virtual Environments

**Phase 03 · Professional Python** &nbsp;|&nbsp; **Level:** Intermediate &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: `venv`, why every project gets its own environment, `pip` and `requirements.txt`, version pins and ranges, comparing versions as numbers, scaffolding a project folder, `.gitignore`, activation on each operating system.

---

## The problem

Project A needs `requests` version 2.31. Project B needs 2.19. Install both into the one Python on your computer and one of them breaks. A **virtual environment** gives each project its own private folder of installed packages, so projects never fight, and anyone can rebuild yours from a short text file called `requirements.txt`.

This closing project of Phase 3 builds the tools around that workflow, using only the standard library so it needs no network. It reads and checks a `requirements.txt` (including version rules), compares versions the correct way, creates a real virtual environment with `venv`, scaffolds a new project folder, and prints the exact activation command for each operating system. The README shows the real `pip` commands you will use day to day.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-28.svg"><img alt="Flow of Program 28, Project Setup with Virtual Environments, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-28.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A workshop bench per project: each bench has its own tools in drawers, a card on the wall lists exactly which tools are needed, and a new person can rebuild the bench from that card alone. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | A virtual environment is a directory with a pyvenv.cfg that points at a base interpreter and its own site-packages, so installs are isolated. requirements.txt records dependencies with PEP 440-style specifiers; pins make builds repeatable. Versions are compared as integer tuples, never as strings. |

<details>
<summary>Text version of the flow</summary>

1. **A requirements.txt** (input): Names with optional version rules, comments and a few mistakes. (`main.py`)
2. **Parse and report problems** (check): Each line is read on its own, so one bad line does not hide the others. (`requirements.py`)
3. **Compare versions as numbers** (work): (1, 10) is newer than (1, 9), which the text "1.10" would get wrong. (`requirements.py`)
4. **A private environment per project** (store): venv makes a folder with its own Python and packages, kept out of Git. (`envtools.py`)
5. **A project anyone can rebuild** (result): scaffold writes the README, the requirements and .gitignore; activation is one command. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Sets up a whole project in a temporary folder, from scaffold to virtual environment. |
| 2 | [`src/projectsetup/requirements.py`](src/projectsetup/requirements.py) | Parsing, version comparison and checking. This is the largest module. |
| 3 | [`src/projectsetup/envtools.py`](src/projectsetup/envtools.py) | Creating and inspecting a virtual environment. |
| 4 | [`src/projectsetup/scaffold.py`](src/projectsetup/scaffold.py) | Creating a project folder with the files every project needs. |
| 5 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 6 | [`tests/test_projectsetup.py`](tests/test_projectsetup.py) | Includes tests that really create a virtual environment. |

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
1. Reading requirements.txt
   requests           ==      2.31.0
   flask-sqlalchemy   >=      3.0
   pytest             ~=      8.1.0
   rich               (any)
   problem: line 6: flask-sqlalchemy is listed twice
   problem: line 7: cannot understand 'numpy>>1.0'
   not pinned to an exact version: ['flask-sqlalchemy', 'pytest', 'rich']

2. Versions are numbers, not text
   '1.10' < '1.9' as text   : True (wrong)
   (1, 10) < (1, 9) as tuple: False (right)
   pytest~=8.1.0    with 8.1.7   -> True
   pytest~=8.1.0    with 8.2.0   -> False
   rich>=13         with 13.0    -> True

3. Does the installed set match?
   missing: ['rich']
   wrong  : flask-sqlalchemy 2.5.1 does not meet >=3.0

4. Scaffolding a project
   created .gitignore
   created README.md
   created requirements.txt
   created src/budget_app/__init__.py
   created tests/test_smoke.py
   requirements.txt now holds:
      flask-sqlalchemy>=3.0
      pytest~=8.1.0
      requests==2.31.0
      rich

5. Creating a virtual environment
   is it a virtual environment? True
   is the project folder one?   False
   pyvenv.cfg has the keys we expect: True
   system packages visible? false
   its Python exists: True
   creating it again is refused

6. Activating, written for each shell
   bash       source .venv/bin/activate
   fish       source .venv/bin/activate.fish
   powershell .venv\Scripts\Activate.ps1
   cmd        .venv\Scripts\activate.bat

7. Are we inside one right now?
   prefix /usr, base /usr             -> inside one? False
   prefix /work/app/.venv, base /usr  -> inside one? True
   (main.py does not print the answer for this very run: it depends on how you started it)
After the with block the folder is gone: True
```

## What happens when you run it

1. `parse_text` reads the sample file one line at a time. A comment or blank line is skipped. `Flask_SQLAlchemy>=3.0` becomes `flask-sqlalchemy` with the operator `>=`. The line `numpy>>1.0` is reported as a problem, and the next line is still read.
2. The second `flask-sqlalchemy` line is reported as listed twice: one package, one rule.
3. `satisfies` pads versions with zeros (`1.2` is `1.2.0`) and compares them as tuples of numbers. For `~=8.1.0` it requires at least 8.1.0 **and** the same `8.1` series, so 8.1.7 passes and 8.2.0 does not.
4. `create_project` writes a layout every project needs, and refuses to touch a folder that already has files in it.
5. `create_venv` builds a real virtual environment with the standard `venv` module, in a temporary folder that is deleted at the end.
6. `activation_command` shows how the same step is written for each shell.

## The commands you will use every day

Run these in the project folder. They need a network connection, so this repo's tests do not run them.

| Step | macOS and Linux | Windows (PowerShell) |
|---|---|---|
| Create the environment | `python3 -m venv .venv` | `py -m venv .venv` |
| Activate it | `source .venv/bin/activate` | `.venv\Scripts\Activate.ps1` |
| The prompt now starts with `(.venv)` | | |
| Install a package | `pip install requests` | `pip install requests` |
| Save what is installed | `pip freeze > requirements.txt` | `pip freeze > requirements.txt` |
| Rebuild it on another machine | `pip install -r requirements.txt` | `pip install -r requirements.txt` |
| Leave the environment | `deactivate` | `deactivate` |
| Delete the environment | delete the `.venv` folder | delete the `.venv` folder |

If PowerShell refuses to run `Activate.ps1`, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, or use the `cmd` form `.venv\Scripts\activate.bat`.

Never commit `.venv/` to Git. It is large, it is specific to one machine, and anyone can recreate it from `requirements.txt`. The generated `.gitignore` already lists it.

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `python -m venv .venv` | Run the `venv` module as a program, creating a folder called `.venv`. |
| `pyvenv.cfg` | A small text file in the environment: where the base Python is, and whether system packages are visible. |
| `bin/` or `Scripts/` | Where the environment's `python`, `pip` and `activate` files are. |
| `sys.prefix` / `sys.base_prefix` | Where Python is running from, and where the base installation is. They differ inside an environment. |
| `==1.2.3` | Exactly this version. Repeatable, but you must update it by hand. |
| `>=1.2` | This or newer. Flexible, but a new release can change your results. |
| `~=1.4.2` | "Compatible": at least 1.4.2, below 1.5. |
| `name` alone | Any version at all. Fine for experiments, risky for anything you ship. |
| `re.compile(...)` | A reusable pattern. Program 35 teaches regular expressions in full. |
| `namedtuple._replace(...)` | A copy of the tuple with one field changed. |
| `@classmethod setUpClass` | Test setup that runs once for the whole group, here to create one environment instead of ten. |

## What changes if you change the code

| Change | What happens |
|---|---|
| Compare `installed >= required` as text in `satisfies` | `1.9` passes `>=1.10`. The range tests fail. |
| Remove `.venv/` from `GITIGNORE` | The environment would be committed. `test_gitignore_keeps_the_environment_out_of_git` fails. |
| `with_pip=False` to `with_pip=True` | A real pip is installed into the environment: it takes seconds and needs `ensurepip`, and some Linux systems do not ship it. |
| Pin everything with `==` | Repeatable builds, but security fixes need a deliberate update. |

## Common mistakes

| Mistake | What you see |
|---|---|
| Installing with the wrong `pip` | `ModuleNotFoundError` when you run the code. Use `python -m pip install ...` so the pip belongs to that Python. |
| Forgetting to activate | The package is installed globally, or the import fails |
| Committing `.venv/` | A huge repository that only works on your machine |
| Comparing versions as text | `1.9` seems newer than `1.10`, with no error |
| Copying a `.venv` folder to another computer | It contains absolute paths and will not work. Rebuild it from `requirements.txt`. |
| `externally-managed-environment` error from `pip` | Your operating system protects its own Python. This is exactly what a virtual environment is for: create one and install there. |

## Tests

32 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `NamesAndVersionsTest` | Normalised names, version tuples, numbers against text and bad versions. |
| `ParseTest` | Pinned lines, spaces and inline comments, unpinned names, skipped lines, bad lines, a whole file with problems, round trip and empty text. |
| `SatisfiesTest` | Exact, not-equal, ranges, compatible release, a one-part `~=`, no version and the installed-versus-required check. |
| `EnvironmentTest` | One real virtual environment: it is one, its config, its Python, refusal to overwrite, paths per system, the prefix test and activation commands. |
| `ScaffoldTest` | Files created, `.gitignore`, bad names, a non-empty folder, an empty one and the generated test. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 3, 5, with 4 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (32 tests) and `./run.sh --solutions` passes (4 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 29, Lazy Number Streams, opens Phase 4, Pythonic Python, with iterators and generators that produce values one at a time.
