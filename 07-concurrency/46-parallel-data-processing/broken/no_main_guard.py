import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

SCRIPT = textwrap.dedent("""
    import multiprocessing

    def work():
        return 1

    context = multiprocessing.get_context("spawn")
    process = context.Process(target=work)      # no `if __name__ == "__main__":` around this
    process.start()
    process.join()
""")

with tempfile.TemporaryDirectory() as folder:
    script = Path(folder) / "no_guard.py"
    script.write_text(SCRIPT, encoding="utf-8")
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, timeout=120, check=False)

print("a child crashed with RuntimeError:", "RuntimeError" in result.stderr)
print("Python explains the cause      :", "bootstrapping phase" in result.stderr)
print("Every spawned child re-imports the file. Without the guard, each child would start more children.")
