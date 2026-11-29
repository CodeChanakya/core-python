# 20 · Scope and Closures Lab

**Phase 02 · Core Programming** &nbsp;|&nbsp; **Level:** Intermediate &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: local, enclosing, global and built-in scope (LEGB), `global`, `nonlocal`, shadowing, closures, functions that return functions, the late-binding trap in loops.

---

## The problem

Where does a variable live, and who can see it? A name made inside a function is private to that call. A name made outside is visible everywhere, but changing it from inside needs a special word. And a function can even remember names from the function that made it, long after that function has finished. These rules decide whether a program is predictable or full of strange surprises.

The Scope and Closures Lab is a set of small, testable experiments. Each function shows one rule, and the tests state the rule as a fact. It ends with the closure trap in loops, the single most common scope bug in real Python code.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-20.svg"><img alt="Flow of Program 20, Scope and Closures Lab, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-20.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | Rooms in a building: a name you write on your own room's whiteboard stays there; to read a name from the hallway you walk out, and a function made inside a room carries a copy of the room's keys with it. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | Name resolution follows LEGB and is decided at compile time: any assignment in a function makes the name local to it. Closures capture variables, not values, so loops need an explicit binding. nonlocal rebinds an enclosing name; mutating an object needs neither keyword. |

<details>
<summary>Text version of the flow</summary>

1. **A name to look up** (input): Python needs to find what a name refers to. (`main.py`)
2. **Search L, E, G, B in order** (check): Local, Enclosing function, Global (module), Built-in. The first match wins. (`scopes.py`)
3. **Assign, and decide where** (work): Assigning creates a local name unless global or nonlocal says otherwise. (`scopes.py`)
4. **A closure keeps its names alive** (store): An inner function holds on to the enclosing names it uses, after the outer call has ended. (`scopes.py`)
5. **Predictable values** (result): Counters that count, multipliers that multiply, and a loop trap that is understood. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Ten short experiments, each ending with what you should see. |
| 2 | [`src/scopes.py`](src/scopes.py) | Read `show_shadowing`, `increment_global`, then `make_counter`. |
| 3 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 4 | [`tests/test_scopes.py`](tests/test_scopes.py) | Each test states one scope rule. |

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
1. Reading a global: 100
2. Changing a global with `global`: 1 2
   the module-level value is now 2
3. Shadowing: (5, 100) -> local 5, global still 100
4. A local name does not survive: 42 then NameError: name 'secret' is not defined

5. Two counters, each with its own memory:
    [1, 2, 3] [11, 12]
6. A closure remembers its factor: 14 21
7. A limiter: 1 0 then RuntimeError: limit reached
8. A shared list: ['[app] start', '[app] work']

9. The loop trap, wrong: [2, 2, 2]
   the loop trap, fixed: [0, 1, 2]
10. LEGB in one function: ('enclosing', 100, 3)
    shadowing a built-in: not a function now | len still works: 3

What a closure holds: 3 (the count of the first counter)
```

## What happens when you run it

1. `increment_global()` declares `global visits`, so `visits += 1` changes the one at module level. Without that line, the same code raises an error (see `broken/unbound_local.py`).
2. `show_shadowing()` makes a *new* local called `LIMIT`. The global `LIMIT` is untouched, which the test confirms.
3. `make_counter()` creates `count` and defines `tick` inside it. When `make_counter` returns, its local names would normally vanish, but `tick` still uses `count`, so Python keeps it alive. That kept name is the closure.
4. Two calls to `make_counter` make two separate `count` variables, so two counters never interfere.
5. `wrong_functions()` makes three lambdas that all refer to the **same** variable `n`. When they are finally called, the loop has ended and `n` is 2.

## The four places a name can live

| Letter | Scope | Where | Example |
|---|---|---|---|
| **L** | Local | Inside the current function | `secret = 42` inside a function |
| **E** | Enclosing | In a function that contains this one | `count` seen from `tick` |
| **G** | Global | At the top of the file | `LIMIT = 100` |
| **B** | Built-in | Provided by Python | `len`, `print`, `range` |

Python looks in that order and stops at the first match.

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `global name` | In this function, `name` means the module-level one, and assignments change it. |
| `nonlocal name` | In this inner function, `name` means the one in the enclosing function. |
| A name assigned anywhere in a function | Local to that whole function (decided before it runs). |
| Reading a name that is not assigned in the function | Looked up in E, G, then B. |
| `lambda n=n: n` | The default argument `n=n` is evaluated **now**, freezing the value. |
| `f.__closure__` | A tuple of the cells a function captured. `cell_contents` shows the value. |
| `globals()` | A dict of the module-level names. |

`nonlocal` and `global` are only needed to **reassign** a name. Changing the contents of a list or dict (`lines.append(...)`) needs neither, because the name still points at the same object.

## What changes if you change the code

| Change | What happens |
|---|---|
| Remove `nonlocal count` | `tick()` raises `UnboundLocalError`. |
| Remove `global visits` | `increment_global()` raises `UnboundLocalError`. |
| `lambda n=n: n` to `lambda: n` | The fix becomes the trap again: `[2, 2, 2]`. |
| Rename the local `LIMIT` to `LIMIT2` | There is nothing to shadow, so the experiment shows nothing. |

## Common mistakes

| Mistake | What you see |
|---|---|
| `visits += 1` in a function without `global` | `UnboundLocalError: cannot access local variable 'visits' where it is not associated with a value` |
| Using a function's local name outside | `NameError: name 'gst' is not defined` |
| Lambdas in a loop that read the loop variable | Every one uses the last value, silently |
| Using many globals | Hard to test: every test must reset them (see `setUp` in the tests) |
| Naming a variable `list`, `len` or `sum` | Hides the built-in; the next call to it fails |

## Tests

17 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `GlobalTest` | Reading, `global`, shadowing, local names staying local, shadowing a built-in and the LEGB order. |
| `ClosureTest` | Counting, a start value, separate memories, multipliers, a limiter (including zero), a shared logger and the closure cell. |
| `LoopTrapTest` | The trap gives `[2, 2, 2]` and the fix gives `[0, 1, 2]`. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 3, 5, with 5 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (17 tests) and `./run.sh --solutions` passes (5 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 21, the Unit Converter Package, moves code into several files and imports it, so a program can grow without turning into one long script.
