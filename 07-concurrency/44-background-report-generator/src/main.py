"""Seven short demos of threads. Nothing printed here depends on how fast anything ran."""
import threading

from reports.counters import SafeCounter, UnsafeCounter
from reports.generator import generate_all
from reports.pipeline import run_pipeline
from reports.report import REGIONS, build_report
from reports.ticker import Ticker


def dollars(cents):
    return f"${cents / 100:,.2f}"


def main():
    print("1. Six reports on a pool of 3 threads, same answers as one after the other")
    pooled = generate_all(REGIONS, workers=3)
    one_by_one = [build_report(region) for region in REGIONS]
    print(f"   {'region':<9}{'orders':>7}{'units':>7}{'revenue':>13}  top product")
    for result in pooled:
        r = result.report
        print(f"   {r.region:<9}{r.orders:>7}{r.units:>7}{dollars(r.revenue):>13}  {r.top_product}")
    print("   identical to building them one by one:", [r.report for r in pooled] == one_by_one)
    print()

    print("2. They finish in one order and come back in another")
    gates = [threading.Event() for _ in REGIONS]
    finished = []

    def reverse_order(region):
        index = REGIONS.index(region)
        if index + 1 < len(REGIONS):
            gates[index + 1].wait(timeout=10)             # wait for the NEXT region to finish first
        report = build_report(region)
        finished.append(region)
        gates[index].set()
        return report

    results = generate_all(REGIONS, workers=len(REGIONS), build=reverse_order)
    print("   finished  :", finished)
    print("   returned  :", [r.region for r in results])
    print()

    print("3. One failing report does not lose the others")
    for result in generate_all(["North", "Atlantis", "South"], workers=2):
        print(f"   {result.region:<9}", "ok" if result.ok else result.error)
    print()

    print("4. A lost update, made to happen every time")
    barrier = threading.Barrier(2, timeout=10)
    unsafe = UnsafeCounter(between=barrier.wait)          # both threads read before either writes
    threads = [threading.Thread(target=unsafe.increment) for _ in range(2)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print("   two increments, UnsafeCounter value:", unsafe.value)
    safe = SafeCounter()
    threads = [threading.Thread(target=lambda: [safe.increment() for _ in range(1000)]) for _ in range(8)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print("   8 threads x 1000 increments, SafeCounter value:", safe.value)
    print()

    print("5. A queue of jobs and three workers")
    outcomes = run_pipeline([1, 2, 3, 4, 5, 6, 0], lambda n: 60 // n, workers=3)
    for number, outcome in zip([1, 2, 3, 4, 5, 6, 0], outcomes, strict=True):
        print(f"   60 // {number} ->", outcome.value if outcome.ok else outcome.error)
    print()

    print("6. A background loop that can be stopped at once")
    enough = threading.Event()

    def tick():
        if ticker.ticks >= 2:
            enough.set()

    with Ticker(0.01, tick) as ticker:
        enough.wait(timeout=10)
    print("   at least 3 ticks happened:", ticker.ticks >= 3)
    count = ticker.ticks
    print("   no more ticks after stop :", ticker.ticks == count and not ticker._thread.is_alive())
    print()

    print("7. The pool's threads are named, and gone when the work is done")
    names = set()
    generate_all(["East", "West"], workers=2, build=lambda region: names.add(threading.current_thread().name) or build_report(region))
    print("   all names start with 'report':", all(name.startswith("report") for name in names))
    print("   threads still running:", [t.name for t in threading.enumerate() if t.name.startswith(("report", "pipeline"))])


if __name__ == "__main__":
    main()
