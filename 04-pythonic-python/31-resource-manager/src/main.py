"""Uses each manager, once normally and once with an error inside."""
import tempfile
from pathlib import Path

import resources as r


def main():
    print("1. A class-based manager")
    events = []
    with r.ManagedResource("db", events) as res:
        events.append(f"using {res.name}")
    print("   normal   :", events)
    events = []
    try:
        with r.ManagedResource("db", events):
            raise ValueError("boom")
    except ValueError:
        print("   an error :", events, "(and the error still reached us)")
    events = []
    with r.ManagedResource("db", events, suppress_errors=True):
        raise ValueError("hidden")
    print("   swallowed:", events, "(returning True from __exit__ hides the error)")
    print()

    print("2. The generator way, with the same result")
    events = []
    with r.opened("file", events) as name:
        events.append(f"using {name}")
    try:
        with r.opened("file", events):
            raise KeyError("x")
    except KeyError:
        pass
    print("  ", events)
    print()

    print("3. Timing a block with a fake clock")
    ticks = iter([10.0, 12.5])
    results = []
    with r.timer(lambda: next(ticks), results):
        pass
    print("   elapsed:", results)
    print()

    print("4. Commit or roll back")
    account = {"balance": 100, "log": 0}
    with r.Transaction(account) as data:
        data["balance"] -= 30
        data["log"] += 1
    print("   after a good block :", account)
    try:
        with r.Transaction(account) as data:
            data["balance"] -= 500
            data["log"] += 1
            raise RuntimeError("insufficient funds")
    except RuntimeError as error:
        print("   the error was     :", error)
    print("   after a failed block:", account, "(unchanged)")
    print()

    print("5. A pool that always gets its connection back")
    pool = r.Pool(2)
    with pool.acquire() as first:
        with pool.acquire() as second:
            print("   holding", first, "and", second, "| free:", pool.free)
            try:
                with pool.acquire():
                    pass
            except RuntimeError as error:
                print("   a third request fails:", error)
    print("   after the blocks, free:", pool.free, "| in use:", pool.in_use)
    try:
        with pool.acquire():
            raise ValueError("crash while holding a connection")
    except ValueError:
        pass
    print("   after a crash,   free:", pool.free, "| in use:", pool.in_use)
    print()

    print("6. Writing a file that is never half-written")
    with tempfile.TemporaryDirectory() as folder:
        target = Path(folder) / "report.txt"
        with r.safe_write(target) as file:
            file.write("version 1\n")
        print("   after a good write:", repr(target.read_text()))
        try:
            with r.safe_write(target) as file:
                file.write("version 2, but then")
                raise OSError("disk full")
        except OSError:
            pass
        print("   after a failed write:", repr(target.read_text()), "| leftover files:", sorted(p.name for p in Path(folder).iterdir()))
    print()

    print("7. Standard library helpers")
    with r.ignoring(ZeroDivisionError):
        1 / 0
    print("   ignoring(ZeroDivisionError): carried on")
    print("   captured output:", repr(r.capture_output(print, "hello", "there")))
    events = []
    r.open_all(["a", "b", "c"], events)
    print("   ExitStack:", events)


if __name__ == "__main__":
    main()
