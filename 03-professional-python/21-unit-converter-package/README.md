# 21 · Unit Converter Package

**Phase 03 · Professional Python** &nbsp;|&nbsp; **Level:** Intermediate &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: modules and packages, `import` / `from ... import` / `as`, `__init__.py`, relative imports, `__name__ == "__main__"`, `__all__`, `python -m`, a custom exception, the module search path.

---

## The problem

Everything so far has fit in two files. Real programs have dozens. Python lets you split a program into **modules** (one `.py` file each) and group related modules into a **package** (a folder), so each file has one job and a clear name, and other code can pull in only what it needs.

The Unit Converter is a real package, `converter`, with a module for length, one for temperature, one for mass, a module of its own errors, and a small command-line front end. You will use it three ways: import it from `main.py`, import one function from one module, and run it from the terminal with `python -m converter`.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-21.svg"><img alt="Flow of Program 21, Unit Converter Package, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-21.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A post office with sorting rooms: every parcel arrives at the front desk, the desk reads the label and sends it to the right room, and each room does only its own kind of parcel. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | A module is a file, a package is a directory of modules. __init__.py runs on first import and sets the public surface, with __all__ for star imports. Relative imports work only inside a package. __name__ is "__main__" for the entry script and the dotted path otherwise. |

<details>
<summary>Text version of the flow</summary>

1. **A value and two unit names** (input): convert(5, "km", "mile") from main.py or from the command line. (`main.py`)
2. **Find the group** (check): core.py looks the unit up in each module's UNITS and raises UnitError for an unknown one. (`core.py`)
3. **Refuse mixed groups** (check): Metres to kilograms makes no sense, so the package raises its own error. (`core.py`)
4. **Convert in the right module** (work): Go through a base unit: source to metres, metres to target. (`length.py`)
5. **One rounded number** (result): Rounded to six places and printed, or an error as text from the command line. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Uses the package in three different ways. |
| 2 | [`src/converter/__init__.py`](src/converter/__init__.py) | What the package shows to the outside world. |
| 3 | [`src/converter/length.py`](src/converter/length.py) | One module in full. `mass.py` and `temperature.py` follow the same shape. |
| 4 | [`src/converter/core.py`](src/converter/core.py) | The function that decides which module handles a conversion. |
| 5 | [`src/converter/cli.py`](src/converter/cli.py) | The command-line wrapper, built so it can be tested. |
| 6 | [`tests/test_converter.py`](tests/test_converter.py) | Known conversions, wrong units and the command line. |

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
This file's __name__ is __main__
The package's __name__ is converter | version 1.0
A module inside it: converter.length

1. converter.convert(...)
   100 c -> f : 212.0
   0 k -> c   : -273.15
   -40 c -> f : -40.0

2. convert(...) imported by name
   5 km -> mile: 3.106856
   1 lb -> g   : 453.59237
   12 INCH -> cm: 30.48

3. one function, renamed
   1 mile in ft: 5280.0

Errors the package raises:
   (1, 'm', 'kg')         -> UnitError: cannot convert length to mass
   (1, 'parsec', 'm')     -> UnitError: unknown unit: 'parsec'
   (-500, 'c', 'k')       -> ValueError: that is colder than absolute zero

The command line, as cli.run() sees it:
   5 km mile      -> 5 km = 3.10686 mile
   abc km m       -> error: 'abc' is not a number
   1 m            -> usage: python -m converter VALUE FROM TO     (for example: 5 km mile)

Units available:
   length: cm, ft, inch, km, m, mile, mm
   mass: g, kg, lb, oz, tonne
   temperature: c, f, k

From a terminal, inside the folder src/:   python -m converter 5 km mile
```

## What happens when you run it

1. `import converter` finds the folder `src/converter/` on the module search path (`run.sh` sets `PYTHONPATH=src`), runs its `__init__.py` once, and keeps the result in `sys.modules`. Importing it again later costs nothing.
2. `__init__.py` imports `convert` from `core.py` with `from .core import ...`. The dot means "this package".
3. `core.py` imports the three unit modules, builds `UNIT_GROUPS` from them and picks the right one for each call.
4. A conversion always goes through a **base unit** (metres, kilograms, Celsius). With three units you need three formulas, not six.
5. `main.py` shows `__name__` is `"__main__"` for the file you run, and `"converter.length"` for a module inside the package.

## The layout

```
src/
  main.py                    the script you run
  converter/                 the package (a folder with __init__.py)
    __init__.py              what the package exposes
    core.py                  chooses the right module
    length.py  mass.py  temperature.py     one job each
    errors.py                UnitError
    cli.py                   command-line wrapper
    __main__.py              makes  python -m converter  work
```

## Ways to import

| You write | You then use | Use it when |
|---|---|---|
| `import converter` | `converter.convert(...)` | You want it clear where each name comes from. |
| `from converter import convert` | `convert(...)` | You use a few names often. |
| `from converter.length import convert_length as metres_to` | `metres_to(...)` | A long or clashing name. |
| `from converter import *` | everything in `__all__` | Rarely. It hides where names come from. |
| `from .core import convert` | `convert(...)` | Inside a package: a **relative** import. |

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `__init__.py` | Marks a folder as a package and runs when it is first imported. |
| `__all__` | The list of names that `import *` brings in. |
| `__name__` | The module's own name. It is `"__main__"` in the file you start. |
| `if __name__ == "__main__":` | Run this part only when the file is started directly, not when it is imported. |
| `__main__.py` | The file `python -m package` runs. |
| `.` / `..` in an import | This package / the package above. |
| `class UnitError(ValueError):` | A new error type that **is a** `ValueError`, so code catching `ValueError` also catches it. |
| `sys.path` | The folders Python searches for modules, in order. |

## What changes if you change the code

| Change | What happens |
|---|---|
| Delete `__init__.py` | Python 3 can still treat the folder as a "namespace package", but your `__all__` and `__version__` are gone and the tests for them fail. Keep the file. |
| Remove `PYTHONPATH=src` | `ModuleNotFoundError: No module named 'converter'` for `main.py` run from elsewhere. |
| `from .errors import UnitError` to `from errors import UnitError` | Works only if the package folder itself is on the path. Inside a package, use the dotted form. |
| Add `"yard"` to `length.UNITS` | Every layer picks it up automatically, with no other change. |

## Common mistakes

| Mistake | What you see |
|---|---|
| A typo in the module name | `ModuleNotFoundError: No module named 'converters'` |
| A name that is not in the module | `ImportError: cannot import name 'squareroot' from 'math'` |
| Naming your file after a standard module (`random.py`, `math.py`) | Your file hides the real one and strange errors follow |
| Two modules importing each other | `ImportError ... partially initialized module` (a circular import). Move the shared code to a third module. |
| `from . import x` in a script run directly | `ImportError: attempted relative import with no known parent package` |

## Tests

28 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `LengthTest` | Kilometres, miles, inches, the same unit, a round trip, zero and capital letters. |
| `MassTest` | Grams, pounds and tonnes. |
| `TemperatureTest` | Boiling, freezing, -40, kelvin both ways, below absolute zero and exactly absolute zero. |
| `ErrorTest` | Mixed groups, an unknown unit, `UnitError` being a `ValueError`, and an error from inside one module. |
| `PackageTest` | `__all__`, module names, and that every group has units. |
| `CommandLineTest` | A good line, the wrong argument count, text that is not a number, errors as text and the unit list. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 3, 4, 5, with 4 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (28 tests) and `./run.sh --solutions` passes (4 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 22, the Expense File Manager, reads and writes files, so your data survives after the program ends.
