import sys
import threading

from procsys import Order, Stats, make_invoice


def hammer(stats, threads, times):
    barrier = threading.Barrier(threads)

    def work():
        barrier.wait()
        for _ in range(times):
            stats.add("hits")

    pool = [threading.Thread(target=work) for _ in range(threads)]
    for thread in pool:
        thread.start()
    for thread in pool:
        thread.join(timeout=60)
    assert not any(thread.is_alive() for thread in pool)


def test_many_threads_add_without_losing_anything():
    stats = Stats()
    old = sys.getswitchinterval()
    sys.setswitchinterval(1e-6)                          # ask Python to switch threads very often, so a missing lock shows up
    try:
        hammer(stats, threads=8, times=6_000)
    finally:
        sys.setswitchinterval(old)
    assert stats.get("hits") == 48_000


def test_amounts_and_unknown_names():
    stats = Stats()
    stats.add("sold", 5)
    stats.add("sold", 2)
    assert stats.get("sold") == 7 and stats.get("never") == 0


def test_make_invoice_text_and_counting():
    stats = Stats()
    assert make_invoice(Order("A1", "KB-1", 2, "Asha"), stats) == "INV-A1 Asha KB-1 x2"
    assert stats.get("invoices") == 1
    assert make_invoice(Order("A2", "KB-1", 1)) == "INV-A2 anonymous KB-1 x1"
