# 26 · Vehicle Hierarchy

**Phase 03 · Professional Python** &nbsp;|&nbsp; **Level:** Intermediate &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: inheritance, parent and child classes, `super()`, overriding a method, extending a method, multi-level inheritance, `isinstance` and `issubclass`, the method resolution order, class attributes that children change.

---

## The problem

A car, a motorcycle and a truck have a lot in common: a brand, a model, a year, a daily rental rate, a way to describe themselves. Writing that three times means fixing every bug three times. **Inheritance** lets you write the common part once in a parent class, and make each child class say only what is different.

This program builds a rental-company vehicle family: `Vehicle` at the top; `Car`, `Motorcycle` and `Truck` below it; and `ElectricCar` below `Car`. Each child reuses what it inherits, changes what it must (**overriding**) and adds to what it inherits by calling the parent through `super()`.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-26.svg"><img alt="Flow of Program 26, Vehicle Hierarchy, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-26.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A family recipe book: grandmother writes the base recipe, each child copies it and changes only the spice, and sometimes a grandchild changes it again. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | A subclass inherits attributes and methods; the method resolution order (C3 linearisation) decides which definition wins. super() delegates along that order. Overrides should respect the parent's contract (the Liskov substitution principle) so callers need not know the concrete class. |

<details>
<summary>Text version of the flow</summary>

1. **A child class names its parent** (input): class Car(Vehicle): starts with everything Vehicle has. (`vehicles.py`)
2. **Set up through the parent** (work): super().__init__(...) runs the parent's setup before the child adds its own attributes. (`vehicles.py`)
3. **Python searches the chain** (check): A method is looked for in the object's class, then its parent, then its grandparent (the MRO). (`vehicles.py`)
4. **Override or extend** (store): Same name replaces the parent's method; super().method() reuses it and adds to it. (`vehicles.py`)
5. **One loop, many behaviours** (result): describe_all and total_rental work on any vehicle without checking its class. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | A small fleet, priced and described, with the inheritance chain printed. |
| 2 | [`src/vehicles.py`](src/vehicles.py) | Read `Vehicle`, then `Car`, then `ElectricCar` to see how a chain builds up. |
| 3 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 4 | [`tests/test_vehicles.py`](tests/test_vehicles.py) | Tests for each class, and for how the classes relate to each other. |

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
The fleet, each described in its own way:
   2022 Maruti Swift (car, 4 wheels), 4 doors
   2021 Tata Nexon (car, 4 wheels), 5 doors
   2020 Royal Enfield Classic (motorcycle, 2 wheels)
   2023 Bajaj Chetak (motorcycle, 2 wheels)
   2019 Ashok Leyland Boss (truck, 6 wheels)
   2024 Tata Tigor EV (electric car, 4 wheels), 4 doors, 26 kWh

Rental cost for 3 days and for 7 days:
   Swift        6,000   12,600
   Nexon        6,000   12,600
   Classic      2,400    5,600
   Chetak       3,000    7,000
   Boss        18,000   42,000
   Tigor EV     7,950   16,800
   total for 3 days: 43,350
   cheapest for 3 days: Classic
   by kind: {'car': 2, 'electric car': 1, 'motorcycle': 2, 'truck': 1}

The chain above an ElectricCar: ElectricCar -> Car -> Vehicle -> object
isinstance(tigor, ElectricCar): True
isinstance(tigor, Car)        : True
isinstance(tigor, Vehicle)    : True
isinstance(tigor, Truck)      : False
type(tigor) is Car            : False (type() ignores inheritance)
issubclass(ElectricCar, Car)  : True

Who defines what, for the ElectricCar:
   age          comes from Vehicle
   describe     comes from ElectricCar
   rental_cost  comes from ElectricCar
   wheels       comes from Vehicle
   daily_rate   comes from ElectricCar

Plain Vehicle says: 2000 Generic Thing (vehicle, 4 wheels)
Class attributes: Vehicle 1000 | Car 2000 | Truck 5000
```

## What happens when you run it

1. `Car("Maruti", "Swift", 2022)` finds `Car.__init__`. It calls `super().__init__(brand, model, year)`, which runs `Vehicle.__init__`. That sets the three shared attributes. Then `Car` sets `doors`.
2. `ElectricCar("Tata", "Tigor EV", 2024, 26)` does the same in two steps: `ElectricCar.__init__` calls `Car.__init__`, which calls `Vehicle.__init__`.
3. `vehicle.rental_cost(7)` is looked up on the object's own class first. For a `Car` that finds the version with the 10% discount. For a plain `Vehicle` it finds the base version. The loop in `main.py` has no `if` for the types: this is called **polymorphism** (Program 27).
4. `ElectricCar.rental_cost` calls `super().rental_cost(days)`, which is `Car`'s version, which itself calls `Vehicle`'s. The price is built up in three layers.
5. The "who defines what" lines search the chain in order and print the first class that has the name in its own namespace.

## The family

```
Vehicle            kind, wheels=4, daily_rate=1000, age, rental_cost, describe
 ├── Car           daily_rate=2000, doors, rental_cost (discount), describe (adds doors)
 │    └── ElectricCar   daily_rate=2500, battery_kwh, rental_cost (adds charging), describe (adds kWh)
 ├── Motorcycle    wheels=2, daily_rate=800, sidecar, rental_cost (sidecar fee)
 └── Truck         wheels=6, daily_rate=5000, capacity_tons, rental_cost (per ton)
```

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `class Car(Vehicle):` | `Car` inherits from `Vehicle`. `Vehicle` is the parent (base, super) class, `Car` the child (sub) class. |
| `super()` | A helper that finds the next class in the chain, so `super().method(...)` calls the parent's version. |
| `super().__init__(...)` | Run the parent's setup. Usually the **first** line of a child's `__init__`. |
| Same method name in the child | **Override**: the child's version is used for child objects. |
| `super().describe() + "..."` | **Extend**: keep what the parent does and add to it. |
| `kind = "car"` in the class body | A class attribute that hides the parent's of the same name, for this class and its children. |
| `Class.__mro__` | The order of classes Python searches: `ElectricCar`, `Car`, `Vehicle`, `object`. |
| `isinstance(x, Car)` | True if `x` is a `Car` or any child of `Car`. |
| `type(x) is Car` | True only for exactly `Car`. It ignores inheritance. |
| `issubclass(A, B)` | True if `A` is `B` or a child of it. |
| `object` | The class every class ends up inheriting from. |
| `vars(cls)` | The names defined directly in that class. |

## What changes if you change the code

| Change | What happens |
|---|---|
| Remove `super().__init__(...)` from `Car` | `car.brand` is missing. `AttributeError`, as in `broken/forgot_super_init.py`. |
| Remove `daily_rate = 2000` from `Car` | Cars are priced like plain vehicles: the class-attribute lookup finds `Vehicle`'s 1000. |
| `super().rental_cost(days)` to `Vehicle.rental_cost(self, days)` in `ElectricCar` | The `Car` weekly discount is skipped. Naming the grandparent directly breaks the chain. |
| Add a method to `Vehicle` | Every child has it at once. |

## Common mistakes

| Mistake | What you see |
|---|---|
| Forgetting `super().__init__` | `AttributeError: 'Car' object has no attribute 'brand'` |
| `super.__init__(...)` | `TypeError: descriptor '__init__' requires a 'super' object but received a 'str'` |
| An override with different parameters | `TypeError: ... missing 1 required positional argument` only when it is called |
| Using inheritance for "has-a" | A `Department` that inherits `list` of employees, instead of holding one. Prefer composition (Program 25). |
| Deep chains of five or six classes | Hard to follow. Two or three levels is plenty. |

## Tests

29 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `VehicleTest` | Base price, zero days, age, a year that is too early and the description. |
| `CarTest` | Inherited and own fields, default doors, the week discount boundary, the parent's checks, the extended description and `str`. |
| `OtherChildrenTest` | Two wheels, the sidecar price, truck pricing by capacity and a truck with nothing to carry. |
| `ElectricCarTest` | All levels of setup, the combined price, the extended description and the chain order. |
| `RelationshipTest` | `isinstance` across the chain, `type` that ignores it, `issubclass` and class-attribute lookup. |
| `FleetFunctionsTest` | `describe_all`, totals, an empty fleet, counts by kind, the cheapest and ties. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 4, 5, with 4 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (29 tests) and `./run.sh --solutions` passes (4 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 27, Payment Methods, makes polymorphism formal with an abstract base class: a promise that every payment type will provide the same methods.
