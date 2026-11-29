# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Print `ElectricCar.__mro__` and say in words what Python does when you call `ev.age(2026)`.

<details>
<summary>Hint 1</summary>

It looks in `ElectricCar`, then `Car`, then `Vehicle`.

</details>

## 2. Beginner

Write `Bicycle(Vehicle)` with two wheels, a daily rate of 150 and a `gears` attribute.

<details>
<summary>Hint 1</summary>

Set the class attributes and call `super().__init__(...)`.

</details>

## 3. Intermediate

Add a `Bus(Vehicle)` with `seats`, and make `rental_cost` charge 20 rupees per seat per day. Test it with the fleet functions.

<details>
<summary>Hint 1</summary>

Copy the `Truck` pattern.

</details>

## 4. Intermediate

Write `LuxuryCar(Car)` charging 50% more than a normal car, and keeping the weekly discount.

<details>
<summary>Hint 1</summary>

`super().rental_cost(days) * 3 // 2`: the discount is already inside the parent's answer.

</details>

## 5. Intermediate

Write `oldest(vehicles, current_year)` returning the oldest vehicle.

<details>
<summary>Hint 1</summary>

It works for every child class without any change: why?

</details>

## 6. Challenge

Replace `isinstance` checks in your own code with polymorphism: give every vehicle a `needs_licence()` method instead of testing the class. Why is that better?

<details>
<summary>Hint 1</summary>

Program 27 is about exactly this idea.

</details>

---

A worked answer to exercises 2, 4, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.
