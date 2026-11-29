# 32 · Typed Product Catalogue

**Phase 04 · Pythonic Python** &nbsp;|&nbsp; **Level:** Intermediate &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: `@dataclass`, default values and `field`, `frozen=True`, `order=True`, `__post_init__` checks, type hints, `Enum`, `Optional` and `X | None`, `dataclasses.replace` and `asdict`.

---

## The problem

A product held in a loose dictionary can hold anything: a misspelt key, a price stored as text, a category nobody agreed on. Nothing complains until something breaks far away. A **dataclass** gives the product a fixed shape, an **Enum** limits the category to a short agreed list, and **type hints** tell readers and tools what each value should be.

The Typed Product Catalogue stores products, checks them when they are created, and answers questions: by category, under a price, sorted, with a discount applied. Nothing is changed in place: a discounted product is a new product.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-32.svg"><img alt="Flow of Program 32, Typed Product Catalogue, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-32.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A shop shelf with labelled slots: each product must fill every slot (name, price, category), and the category slot only accepts the four tags printed on the shelf. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | @dataclass generates __init__, __repr__ and __eq__ from the annotated fields; frozen adds __setattr__ guards and hashing, order adds comparison methods over the compared fields. Type hints are not enforced at run time, so __post_init__ carries the checks that matter. Enum members are singletons compared with is. |

<details>
<summary>Text version of the flow</summary>

1. **A text row** (input): Name, price and category arrive as strings, for example from a file. (`main.py`)
2. **Parse the category** (work): Category.parse turns text into an Enum member or raises a clear error. (`catalogue.py`)
3. **Create the Product** (check): __post_init__ rejects negative prices, empty names and a price that is not an int. (`catalogue.py`)
4. **Store it frozen** (store): The product cannot change; a discount builds a new one with replace. (`catalogue.py`)
5. **Sorted answers** (result): Queries return sorted lists of products, never half-built ones. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Builds a small catalogue and asks it questions. |
| 2 | [`src/catalogue.py`](src/catalogue.py) | Read `Category`, then `Product`, then `Catalogue`. |
| 3 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 4 | [`tests/test_catalogue.py`](tests/test_catalogue.py) | Bad data is rejected, and nothing is changed in place. |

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
1. A product is a small, fixed shape
   Product(price_cents=2999, name='Python Basics', category=<Category.BOOKS: 'books'>, tags=('learning', 'python'), sku='B-1')
   describe: Python Basics (books) $29.99

2. It cannot be changed after creation
   assigning to a field raised FrozenInstanceError
   discounted 20%: $23.99 | original still $29.99

3. Bad data is rejected when the product is created
   negative price  -> ValueError: price cannot be negative
   empty name      -> ValueError: name cannot be empty
   price as text   -> TypeError: price_cents must be an int
   unknown category-> ValueError: unknown category 'gadgets'; choose from books, food, tools, toys

4. Asking the catalogue
   books, cheapest first: ['Python Basics', 'Testing Handbook']
   under $15.00         : ['Dark Chocolate', 'Hammer']
   tagged 'learning'    : ['Python Basics', 'Testing Handbook']
   total value          : $95.74
   per category         : {'books': 2, 'food': 1, 'tools': 1, 'toys': 1}
   find a missing name  : None

5. Back to plain data
   {'price_cents': 2999, 'name': 'Python Basics', 'category': 'books', 'tags': ('learning', 'python'), 'sku': 'B-1'}
```

## What happens when you run it

1. Each text row goes through `from_row`. `Category.parse(" toys ")` strips and lowercases the text, then looks it up. An unknown word raises a `ValueError` that lists the allowed ones.
2. `Product(...)` is created. The `@dataclass` decorator wrote `__init__`, `__repr__` and `__eq__` for you from the annotated fields. Right after `__init__`, `__post_init__` runs the checks.
3. Because the class is `frozen=True`, `book.price_cents = 1` raises `FrozenInstanceError`. `discounted(20)` calls `replace(...)`, which builds a **new** product with one field changed.
4. `order=True` lets products be sorted. Only fields with `compare=True` take part, so the order is by price, then name. Category, tags and SKU are marked `compare=False`.
5. `Catalogue` is a normal dataclass with a list. The list uses `default_factory=list`, so each catalogue gets its own.
6. Money is stored as whole cents (`int`), so there is no `0.1 + 0.2` surprise.

## Type hints do not check anything by themselves

```python
price_cents: int      # a hint for readers and tools such as mypy (Phase 6)
```

Python does not stop you from passing `"100"` there. That is why `__post_init__` checks the type itself. Tools like `mypy` read the hints without running the program, and Program 43 uses them.

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `@dataclass` | Writes `__init__`, `__repr__` and `__eq__` from the annotated fields. |
| `frozen=True` | Fields cannot be assigned after creation. |
| `order=True` | Adds `<`, `<=`, `>`, `>=` comparing fields in order. |
| `field(default=...)` | A default value for one field. |
| `field(default_factory=list)` | A function called to build a fresh default for every object. |
| `field(compare=False)` | Leave this field out of `==` and sorting. |
| `__post_init__` | Runs right after the generated `__init__`. Put checks here. |
| `replace(obj, a=1)` | A copy of `obj` with `a` changed. |
| `asdict(obj)` | Turn a dataclass into a plain dictionary. |
| `Enum` | A closed set of named values. Compare members with `is`. |
| `str | None` | "A string or `None`". The same as `Optional[str]`. |
| `tuple[str, ...]` | A tuple of any number of strings. |
| `list[Product]` | A list whose items are products. |
| `raise ... from None` | Hide the lookup error behind the clearer one. |

## What changes if you change the code

| Change | What happens |
|---|---|
| Remove `frozen=True` | Products can be edited in place, and are no longer hashable. |
| Make `category` `compare=True` | Sorting would need categories to be comparable, and an Enum is not by default. |
| Replace `default_factory=list` with `[]` | The class cannot even be created: `ValueError: mutable default`. |
| Remove the `isinstance(..., bool)` check | `Product(True, ...)` is accepted as a price of 1 cent. |

## Common mistakes

| Mistake | What you see |
|---|---|
| `items: list = []` | `ValueError: mutable default <class 'list'> for field items is not allowed: use default_factory` |
| A required field after a default | `TypeError: non-default argument 'price' follows default argument` |
| Assigning to a frozen field | `FrozenInstanceError: cannot assign to field 'x'` |
| Comparing Enum members with `==` to a string | `Category.BOOKS == "books"` is `False` |
| Trusting a hint to check types | Wrong types pass silently at run time |

## Tests

23 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `CategoryTest` | Parsing ignores case and spaces, rejects unknown text, and members are unique objects. |
| `ProductTest` | Price text, type and value checks, frozen, sort order, equality, discounts and their limits. |
| `CatalogueTest` | Duplicates, category and price queries, find, totals, tags and no shared lists. |
| `ConversionTest` | Rows to products, rounding and products back to dictionaries. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 3, 5, with 6 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (23 tests) and `./run.sh --solutions` passes (6 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 33, the Word Frequency Analyzer, counts and groups data with `collections` and `itertools`.
