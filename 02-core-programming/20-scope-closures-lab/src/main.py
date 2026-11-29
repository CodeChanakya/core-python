"""Ten short experiments."""
import scopes


def main():
    print("1. Reading a global:", scopes.read_global())
    print("2. Changing a global with `global`:", scopes.increment_global(), scopes.increment_global())
    print("   the module-level value is now", scopes.visits)
    print("3. Shadowing:", scopes.show_shadowing(), "-> local 5, global still", scopes.LIMIT)
    print("4. A local name does not survive:", scopes.local_stays_local(), "then", end=" ")
    try:
        print(secret)                     # noqa: F821
    except NameError as error:
        print("NameError:", error)
    print()

    tick = scopes.make_counter()
    other = scopes.make_counter(10)
    print("5. Two counters, each with its own memory:")
    print("   ", [tick(), tick(), tick()], [other(), other()])
    double, triple = scopes.make_multiplier(2), scopes.make_multiplier(3)
    print("6. A closure remembers its factor:", double(7), triple(7))
    limited = scopes.make_limiter(2)
    print("7. A limiter:", limited(), limited(), end=" ")
    try:
        limited()
    except RuntimeError as error:
        print("then RuntimeError:", error)
    log = scopes.make_logger("app")
    log("start")
    print("8. A shared list:", log("work"))
    print()

    print("9. The loop trap, wrong:", scopes.wrong_functions())
    print("   the loop trap, fixed:", scopes.right_functions())
    print("10. LEGB in one function:", scopes.which_scope())
    print("    shadowing a built-in:", scopes.builtin_shadow(), "| len still works:", len("abc"))
    print()

    print("What a closure holds:", tick.__closure__[0].cell_contents, "(the count of the first counter)")


if __name__ == "__main__":
    main()
