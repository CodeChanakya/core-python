"""Three ways to use the converter package."""
import converter                                          # 1. import the package, use converter.name
from converter import UnitError, convert                  # 2. import chosen names
from converter.length import convert_length as metres_to  # 3. one function from one module, renamed with `as`
from converter import cli


def main():
    print("This file's __name__ is", __name__)
    print("The package's __name__ is", converter.__name__, "| version", converter.__version__)
    print("A module inside it:", converter.length.__name__)
    print()

    print("1. converter.convert(...)")
    print("   100 c -> f :", converter.convert(100, "c", "f"))
    print("   0 k -> c   :", converter.convert(0, "k", "c"))
    print("   -40 c -> f :", converter.convert(-40, "c", "f"))
    print()

    print("2. convert(...) imported by name")
    print("   5 km -> mile:", convert(5, "km", "mile"))
    print("   1 lb -> g   :", convert(1, "lb", "g"))
    print("   12 INCH -> cm:", convert(12, "INCH", "cm"))
    print()

    print("3. one function, renamed")
    print("   1 mile in ft:", metres_to(1, "mile", "ft"))
    print()

    print("Errors the package raises:")
    for args in [(1, "m", "kg"), (1, "parsec", "m"), (-500, "c", "k")]:
        try:
            convert(*args)
        except (UnitError, ValueError) as error:
            print(f"   {args!s:<22} -> {type(error).__name__}: {error}")
    print()

    print("The command line, as cli.run() sees it:")
    for arguments in (["5", "km", "mile"], ["abc", "km", "m"], ["1", "m"]):
        print(f"   {' '.join(arguments):<14} -> {cli.run(arguments)}")
    print()
    print("Units available:")
    for line in cli.list_units():
        print("  ", line)
    print()
    print("From a terminal, inside the folder src/:   python -m converter 5 km mile")


if __name__ == "__main__":
    main()
