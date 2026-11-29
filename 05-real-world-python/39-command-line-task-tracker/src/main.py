"""Runs a script of command lines against a temporary tasks file."""
import io
import tempfile
from datetime import date
from pathlib import Path

from tracker import cli

TODAY = date(2026, 3, 2)


def main():
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "tasks.json"

        def run(*words):
            """Run `tracker <words>` and show what it printed and what code it returned."""
            out, err = io.StringIO(), io.StringIO()
            code = cli.main(["--file", str(path), *words], today=TODAY, out=out, err=err)
            print(("$ tracker " + " ".join(f'"{w}"' if " " in w or not w else w for w in words)).rstrip())
            for line in out.getvalue().splitlines():
                print("  " + line)
            for line in err.getvalue().splitlines():
                # The wording of argparse's own complaints changes between Python versions, so hide it.
                print("  [stderr] " + ("tracker: error: ..." if line.startswith("tracker: error:") else line))
            if code:
                print(f"  (exit code {code})")

        print("1. Adding tasks")
        run("add", "Buy", "milk")
        run("add", "Write report", "--priority", "high", "--due", "2026-03-10", "-t", "work", "-t", "urgent")
        run("add", "Call the bank", "--due", "2026-02-20")
        run("add", "Plan trip", "-p", "low", "-d", "2026-04-01", "--tag", "fun")
        print()

        print("2. Listing")
        run("list")
        run("list", "--sort", "due")
        run("list", "--sort", "priority")
        run("list", "--tag", "work")
        run("list", "--overdue")
        print()

        print("3. Finishing tasks")
        run("done", "1")
        run("done", "1")
        run("list")
        run("list", "--status", "all")
        run("list", "--status", "done")
        print()

        print("4. One task, and the totals")
        run("show", "2")
        run("stats")
        print()

        print("5. Removing (ids are never reused)")
        run("remove", "4")
        run("add", "Another one")
        run("list", "--status", "all")
        print()

        print("6. Wrong usage gives exit code 2")
        run()
        run("frobnicate")
        run("add")
        run("add", "")
        run("add", "Thing", "--priority", "urgent")
        run("add", "Thing", "--due", "2026-13-01")
        run("done", "abc")
        run("done", "0")
        run("-v", "-q", "list")
        print()

        print("7. A task that is not there gives exit code 1")
        run("done", "99")
        run("show", "99")
        print()

        print("8. How much the tool says")
        run("-v", "done", "3")
        run("-vv", "list", "--tag", "work")
        run("add", "Old news", "--due", "2026-01-01")
        run("-q", "add", "Old news again", "--due", "2026-01-01")
        print()

        print("9. --version and --help")
        out = io.StringIO()
        print("   --version:", cli.main(["--version"], out=out), repr(out.getvalue().strip()))
        out = io.StringIO()
        print("   --help   :", cli.main(["--help"], out=out), "| first word:", out.getvalue().split()[0])
        print()

        print("10. A damaged file")
        path.write_text("this is not JSON", encoding="utf-8")
        run("list")
        path.unlink()
        run("list")


if __name__ == "__main__":
    main()
