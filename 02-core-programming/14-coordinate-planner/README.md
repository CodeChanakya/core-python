# 14 · Coordinate Planner

**Phase 02 · Core Programming** &nbsp;|&nbsp; **Level:** Beginner &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: tuples, packing and unpacking, `*rest`, swapping, tuples as dictionary keys, `namedtuple`, returning several values, immutability.

---

## The problem

A point on a map is two numbers that belong together: x and y. A list could hold them, but a list invites changes, and nobody wants a point that quietly moves. A tuple is a fixed group. Once made, it cannot be edited, which makes it safe to pass around and safe to use as a dictionary key.

The Coordinate Planner stores places as tuples, measures distances, finds the nearest stop, walks a route, and shows the tuple tricks you will see in real Python code every day: unpacking, swapping, returning several values and `namedtuple`.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-14.svg"><img alt="Flow of Program 14, Coordinate Planner, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-14.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A set of map pins: each pin has a fixed position that you can read, measure and compare, but never edit. To move a pin you make a new one. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | Tuples are immutable sequences, so they are hashable when their items are, and can be dictionary keys or set members. Returning several values is really returning one tuple. namedtuple adds field names without losing tuple behaviour. |

<details>
<summary>Text version of the flow</summary>

1. **Points as tuples** (input): (3, 4) and four named Stop pins. (`main.py`)
2. **Unpack into names** (work): x, y = point splits the pair; first, *rest = items splits a longer one. (`planner.py`)
3. **Measure and compare** (check): distance, manhattan and nearest use the unpacked numbers. (`planner.py`)
4. **Never edit, always rebuild** (store): move returns a new tuple. The original stays as it was. (`planner.py`)
5. **Distances, a route and a box** (result): Numbers and tuples printed in order. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Four stops and a route, with unpacking along the way. |
| 2 | [`src/planner.py`](src/planner.py) | Read `distance`, `nearest` and `route_length` in that order. |
| 3 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 4 | [`tests/test_planner.py`](tests/test_planner.py) | Includes a test that a tuple really cannot be changed. |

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
Point: (3, 4) -> x is 3 and y is 4
Type: tuple | length: 2
Distance to the origin: 5.0
Manhattan distance: 7
Midpoint of the origin and (3, 4): (1.5, 2.0)
Moved by (2, -1): (5, 3) | original: (3, 4)
Axes swapped: (4, 3)

Stops:
  Library  at (3, 4)
  Market   at (6, 8)
  Station  at (1, 1)
  Park     at (10, 2)
Nearest to the origin: Station
Walking all four in order: 27.66
A Stop is still a tuple: Stop(name='Library', x=3, y=4) | first item: Library

Bounding box: ((1, 1), (10, 8))
First stop: Library | others: ['Market', 'Station', 'Park']
Visits: [((1, 1), 2), ((2, 2), 1)]

Swapped without a temporary variable: 2 1
A one-item tuple needs a comma: (5,) | without it: int
```

## What happens when you run it

1. `x, y = point` unpacks `(3, 4)`: `x` is 3 and `y` is 4.
2. `distance(ORIGIN, point)` unpacks both points and applies Pythagoras: `sqrt(3**2 + 4**2)` is 5.0.
3. `move(point, 2, -1)` builds `(5, 3)`. The original `(3, 4)` is printed after to show it did not change.
4. `nearest` uses `min` with a `key`, which says "compare the stops by their distance".
5. `Stop("Library", 3, 4)` is a tuple that also answers to `.name`, `.x` and `.y`.

## Tuple or list?

| | List | Tuple |
|---|---|---|
| Written | `[1, 2]` | `(1, 2)` or just `1, 2` |
| Changeable | Yes | No |
| Use as a dict key | No | Yes, if its items are fixed too |
| Typical use | A growing collection of similar things | A fixed record: a point, a date, a pair |

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `(3, 4)` | A tuple of two items. The comma is what makes it a tuple. |
| `(5,)` | A tuple of one item. `(5)` is only the number 5. |
| `x, y = point` | Unpack: first item to `x`, second to `y`. The counts must match. |
| `first, *rest = items` | `rest` takes everything left, always as a list. |
| `a, b = b, a` | Swap. The right side is a tuple built first, so no temporary variable is needed. |
| `_` | A name that says "I do not need this value". |
| `namedtuple("Stop", ["name", "x", "y"])` | Makes a new tuple type whose items have names. |
| `stop.x` or `stop[1]` | Both read the same item. |
| `zip(*points)` | The star spreads the pairs out as separate arguments, so `zip` turns rows into columns. |
| `min(items, key=f)` | The smallest item when each is judged by `f(item)`. |

## What changes if you change the code

| Change | What happens |
|---|---|
| `return (x + dx, y + dy)` to editing `point` | Impossible: tuples reject changes. That is the point. |
| Use a list for each point | Everything still runs, but nothing stops a function from moving a point by accident, and `visit_counts` fails because lists cannot be keys. |
| Remove the key in `nearest` | `min` compares whole stops, so it picks the first name alphabetically. |
| `Stop` fields reordered | Every `Stop("Library", 3, 4)` call changes meaning. |

## Common mistakes

| Mistake | What you see |
|---|---|
| `point[0] = 10` | `TypeError: 'tuple' object does not support item assignment` |
| `x, y = (1, 2, 3)` | `ValueError: too many values to unpack (expected 2)` |
| `single = (5)` | It is an `int`. `len(single)` raises `TypeError`. |
| Using a list as a dict key | `TypeError: unhashable type: 'list'` |

## Tests

19 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `MeasureTest` | The 3-4-5 triangle, both directions, zero distance, Manhattan distance and the midpoint. |
| `TupleBehaviourTest` | Cannot assign, move returns a new tuple, swap, min and max, star unpacking, an empty input, keys in a dict and ordering. |
| `RouteTest` | Nearest stop, none to choose from, route length, an empty route, bounding box and the namedtuple. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 3, 6, with 5 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (19 tests) and `./run.sh --solutions` passes (5 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 15, the Unique Visitors Tracker, uses sets to count who came without counting anyone twice.
