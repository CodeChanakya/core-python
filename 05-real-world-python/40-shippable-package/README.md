# 40 · Shippable Package

**Phase 05 · Real-World Python** &nbsp;|&nbsp; **Level:** Intermediate &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: `pyproject.toml` (`[build-system]`, `[project]`, dependencies, extras, scripts), the `src` layout, version numbers and how they compare, what a wheel really is (a zip with `METADATA`, `WHEEL` and `RECORD`), installing and uninstalling, `sys.path`, `importlib.metadata`, `tomllib`, and a Phase 5 project that joins files, JSON-style data, paths, `argparse`, regular expressions, dataclasses and context managers.

---

## The problem

Code on your own machine is not yet something other people can use. To **ship** it you describe it in one file (`pyproject.toml`: its name, version, Python requirement, dependencies and command-line entry point), turn it into a **wheel** (the file `pip install` actually installs), and make sure the version numbers agree and the files inside are the ones you meant. This is the last step between "it works for me" and `pip install yourname`.

The Shippable Package project closes Phase 5. It contains a small, real, buildable package in `example/` (a word-counting tool called `wordtools`), and a tool in `src/shippable/` that does what `pip` and `build` do, using only the standard library: it reads and checks `pyproject.toml`, compares versions, builds a wheel by hand, checks every file against its recorded hash, refuses unsafe wheels, installs the wheel into a temporary folder, imports it, runs its command, and uninstalls it. Nothing is downloaded, so the run is the same every time, and by the end a wheel is no longer mysterious.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-40.svg"><img alt="Flow of Program 40, Shippable Package, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-40.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | Shipping a parcel: you fill in the label (pyproject.toml), pack the goods in a box with a packing list (the wheel and its RECORD), check every item against the list, and the receiver unpacks it into the right shelf and can return it by the same list. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | A pure-Python wheel is a zip with a fixed layout: package files plus NAME-VERSION.dist-info/{METADATA,WHEEL,RECORD,entry_points.txt}. Installers verify RECORD hashes, reject path traversal, and unpack into site-packages; console scripts are generated from entry_points. importlib.metadata reads the same dist-info at run time, which is why version("x") and entry_points() work without importing x. |

<details>
<summary>Text version of the flow</summary>

1. **A project folder** (input): pyproject.toml, src/<package>/ and a README. (`example/pyproject.toml`)
2. **Check the label** (work): tomllib reads the file and problems() lists anything wrong before anything is built. (`project.py`)
3. **Agree on the version** (check): pyproject.toml and __version__ must say the same, and versions compare as numbers. (`versions.py`)
4. **Pack the wheel** (store): A zip with the files, METADATA, WHEEL, entry_points and a RECORD of every hash. (`wheel.py`)
5. **Verify, install, run** (result): Hashes are checked, unsafe paths refused, the package imports, its command runs, and uninstall removes only what RECORD lists. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Walks through the whole journey: check, build, verify, install, import, run, uninstall. |
| 2 | [`example/pyproject.toml`](example/pyproject.toml) | A real project file. Read it before anything else. |
| 3 | [`example/src/wordtools/`](example/src/wordtools/) | The package that gets shipped: `core.py`, `cli.py`, `__main__.py`, `__init__.py`. |
| 4 | [`src/shippable/project.py`](src/shippable/project.py) | Reading and checking `pyproject.toml`, and checking that the version appears the same everywhere. |
| 5 | [`src/shippable/versions.py`](src/shippable/versions.py) | Why `1.10.0` is newer than `1.9.0`, and where text comparison goes wrong. |
| 6 | [`src/shippable/wheel.py`](src/shippable/wheel.py) | Building, verifying, installing and uninstalling a wheel. |
| 7 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 8 | [`tests/test_shippable.py`](tests/test_shippable.py) | Everything above, plus unsafe and tampered wheels. |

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
1. The project file
   name           : wordtools
   version        : 0.3.0
   requires-python: >=3.12
   command        : {'wordtools': 'wordtools.cli:main'}
   extras         : {'dev': ['pytest>=8']}
   build backend  : setuptools.build_meta
   problems found : []
   packages in src: ['wordtools']

2. Version numbers are not text
   '1.10.0' < '1.9.0' as text    : True
   1.10.0 < 1.9.0 as versions    : False
   oldest to newest              : ['0.9.9', '1.0.0a1', '1.0.0b2', '1.0.0rc1', '1.0.0rc2', '1.0.0']
   bump 1.4.7 by patch/minor/major: ['1.4.8', '1.5.0', '2.0.0']
   Python 3.12 / 3.13 / 3.11 fit '>=3.12,<4': [True, True, False]

3. Mistakes in a project file are found before building
   - [build-system] needs build-backend
   - project name 'bad name!' is not valid (use letters, digits, - _ and .)
   - version '1.2' is not like 1.2.3 or 1.2.3rc1
   - requires-python is missing
   - dependencies: cannot read '??'
   - script 'tool' must be module:function, not 'tool.main'
   a requirement, read apart: Requirement(name='requests', extras=('security',), spec='>=2.31,<3', marker="python_version >= '3.8'")

4. Building a wheel
   file name: wordtools-0.3.0-py3-none-any.whl
      wordtools-0.3.0.dist-info/METADATA
      wordtools-0.3.0.dist-info/RECORD
      wordtools-0.3.0.dist-info/WHEEL
      wordtools-0.3.0.dist-info/entry_points.txt
      wordtools/__init__.py
      wordtools/__main__.py
      wordtools/cli.py
      wordtools/core.py
   METADATA : {'Name': 'wordtools', 'Version': '0.3.0', 'Requires-Python': '>=3.12'}
   a RECORD row for b'print(1)\n': ['pkg/a.py', 'sha256=zEIVUIj8pXMHWNtysqW8ozESqUHfqi1DCY7EIs5OohM', '9']
   building twice gives the same bytes: True

5. Checking a wheel
   problems in the new wheel: []
   tampered copy: wordtools/core.py does not match its recorded hash or size
   installing it   : refused

6. Installing, importing and running
   before installing: No module named 'wordtools'
   files written    : 8 | installed: {'wordtools': '0.3.0'}
   import works     : 0.3.0 hello-world
   metadata version : 0.3.0
   command found    : wordtools -> wordtools.cli:main
   running it       :
the 2
and 1
   exit code        : 0
   outside the block, the import fails again: the folder is no longer on sys.path

7. A wheel cannot write outside its folder
   refused: unsafe path inside the wheel: '../escaped.txt'
   escaped.txt was created: False

8. Uninstalling
   files removed: 8
   left in site-packages: [] | installed: {}
   again: wordtools is not installed

9. The version must agree everywhere
   example project: versions agree
   after editing one place: pyproject.toml says 0.4.0 but wordtools/__init__.py says 0.3.0
   a broken project file : pyproject.toml has problems: project name None is not valid (use letters, digits, - _ and .); version is missing; requires-python is missing
```

## What happens when you run it

1. `tomllib.load` reads `example/pyproject.toml`. The file has three parts you should know. `[build-system]` says which tool builds the package. `[project]` holds the name, version, Python requirement, dependencies and the **command** to create (`wordtools = "wordtools.cli:main"` means "run function `main` in module `wordtools.cli`"). `[tool.setuptools.packages.find]` tells that tool to look in `src/`.
2. `problems()` returns a list of everything wrong, so you fix all mistakes in one go. An empty list means the file can be built.
3. `Version.parse` splits `1.10.0` into three numbers, so it correctly compares as newer than `1.9.0`. Text comparison does not, because `"1"` followed by `"0"` is less than `"9"`. A pre-release such as `1.0.0rc1` sorts **before** `1.0.0`.
4. `build_wheel` collects every file under `src/` (skipping `__pycache__`), and adds a `.dist-info` folder with three files that every wheel has:
   - `METADATA`: name, version, requirements, readme. It uses the same format as e-mail headers.
   - `WHEEL`: how the wheel itself was made.
   - `RECORD`: **every file with its SHA-256 hash and size**.
   Then it writes the lot into a zip file with fixed timestamps, so two builds give the same bytes.
5. `verify_wheel` re-reads each file, hashes it, and compares with `RECORD`. One changed letter in `core.py` is caught. `install_wheel` refuses to continue if there is any difference.
6. `install_wheel` also checks every name inside the wheel, because a zip can contain `../escaped.txt`. A wheel that tries to write outside its folder is refused. This is called path traversal, and it is the reason installers never trust a file name blindly.
7. Installing is just **unpacking** into a folder (here a temporary stand-in for `site-packages`). To import from it, that folder must be on `sys.path`. `imported_from` adds it and, afterwards, removes it and forgets the modules, so the demo leaves nothing behind. `importlib.invalidate_caches()` makes Python notice folders created after it started.
8. `importlib.metadata.version("wordtools")` and `entry_points(...)` read the `.dist-info` folder. That is how `pip list` and the `wordtools` command are found, without importing the package.
9. `uninstall` deletes exactly the files named in `RECORD`, and then any folders that became empty. Files that are not in `RECORD` (like another package's) are left alone.

## The real commands

Everything above is what these do for you:

```text
python -m pip install build        # once
python -m build example            # makes dist/wordtools-0.3.0.tar.gz and dist/wordtools-0.3.0-py3-none-any.whl
python -m pip install example      # install from the folder
python -m pip install -e example   # editable install: changes show at once
wordtools the cat and the hat      # the command from [project.scripts]
python -m wordtools --version      # works because of __main__.py
python -m pip uninstall wordtools
```

Publishing to PyPI is one more command (`twine upload dist/*`) and needs an account, so this course stops short of it.

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `[build-system] requires` | What must be installed to build the package. |
| `build-backend` | The module that does the building (`setuptools.build_meta`). |
| `[project] name`, `version` | What the package is called, and its number. |
| `requires-python = ">=3.12"` | `pip` refuses to install it on older Python. |
| `dependencies = [...]` | Other packages it needs, with version rules. |
| `[project.optional-dependencies]` | Extras such as `pip install wordtools[dev]`. |
| `[project.scripts]` | Commands to create: `name = "module:function"`. |
| `src/` layout | Code lives in `src/<package>/`, so tests cannot accidentally import the folder instead of the installed package. |
| `__version__` | A copy of the version inside the code. It must match `pyproject.toml`. |
| `__main__.py` | Runs when you use `python -m <package>`. |
| wheel | A zip named `name-version-py3-none-any.whl`. |
| `.dist-info/METADATA` | Name, version, requirements, description. |
| `.dist-info/RECORD` | Every file with its `sha256=` hash and size. |
| `sdist` (`.tar.gz`) | The source package. `pip` builds it into a wheel when no wheel exists. |
| `tomllib.load(file)` | Read TOML. The file must be opened with `"rb"`. |
| `sys.path` | The list of folders Python searches for imports. |
| `importlib.metadata` | Read installed package information. |
| `hashlib.sha256(data)` | A fingerprint of bytes. A different file gives a different hash. |
| `zipfile.ZipFile` | Read and write zip files. |

## What changes if you change the code

| Change | What happens |
|---|---|
| Change the version in `pyproject.toml` only | `check_versions` reports that the two numbers differ. |
| Remove the `ZipInfo` with a fixed date | Every build has a new timestamp, so no two builds are identical. |
| Skip the `_check_member_name` call | A hostile wheel can write a file anywhere you can. |
| Leave out `importlib.invalidate_caches()` | A just-installed package may not be found by the running program. |
| Put the package in the project root, not `src/` | The `src` layout and `packages.find` setting must change together. |

## Common mistakes

| Mistake | What you see |
|---|---|
| Installing, then importing from another Python | `ModuleNotFoundError`, because each Python has its own site-packages |
| Version in two places that disagree | `--version` shows one number and PyPI shows another |
| Comparing versions as text | `1.10.0` sorts before `1.9.0` |
| Forgetting `__init__.py` | The folder is not found as a package |
| `tomllib.load(open(path))` | `TypeError: File must be opened in binary mode` |
| Uploading the same version twice | PyPI refuses: a released version can never be replaced |
| Shipping tests and cache files by accident | A larger wheel, and files nobody asked for |

## Tests

47 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `VersionTest` | Parsing, bad versions, numeric ordering, pre-releases before finals, operators, bumping, hashing and Python requirement rules. |
| `ProjectTest` | Name normalising, the example file, ten kinds of problem, requirements, and the version agreeing in both places. |
| `BuildTest` | File name, exact contents, no cache files shipped, METADATA, entry points, RECORD rows, repeatable bytes and refusing bad projects. |
| `VerifyTest` | Changed, missing and extra files, a missing RECORD, and tampered wheels not being installed. |
| `InstallTest` | Installing, importing, forgetting modules afterwards, finding metadata and the command, uninstalling and five unsafe names. |
| `ExampleTest` | The `wordtools` functions and command, tested directly from `example/src`. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 3, 5, with 6 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (47 tests) and `./run.sh --solutions` passes (6 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Phase 6 starts with Program 41, Automated Business Logic Tests, where `pytest` replaces `unittest` and tests get fixtures and parametrisation.
