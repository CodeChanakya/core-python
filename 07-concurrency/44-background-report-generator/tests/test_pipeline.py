import threading

import pytest

from reports.pipeline import Outcome, run_pipeline


def test_results_come_back_in_input_order():
    outcomes = run_pipeline(range(50), lambda n: n * n, workers=4)
    assert [o.value for o in outcomes] == [n * n for n in range(50)]
    assert all(o.ok for o in outcomes)


def test_errors_are_captured_per_item():
    outcomes = run_pipeline([4, 0, 5], lambda n: 20 // n, workers=2)
    assert outcomes == [Outcome(True, 5, None), Outcome(False, None, "ZeroDivisionError: integer division or modulo by zero"),
                        Outcome(True, 4, None)]


def test_no_items():
    assert run_pipeline([], len) == []


def test_one_worker():
    assert [o.value for o in run_pipeline("abc", str.upper, workers=1)] == ["A", "B", "C"]


def test_more_workers_than_items():
    assert [o.value for o in run_pipeline([1, 2], lambda n: n + 1, workers=10)] == [2, 3]


def test_a_small_queue_makes_the_producer_wait_but_everything_still_arrives():
    assert [o.value for o in run_pipeline(range(100), lambda n: n, workers=2, maxsize=1)] == list(range(100))


def test_workers_are_stopped_and_joined():
    run_pipeline(range(10), lambda n: n, workers=4)
    assert not [t for t in threading.enumerate() if t.name.startswith("pipeline")]


def test_every_item_is_handled_exactly_once():
    seen = []
    lock = threading.Lock()

    def note(n):
        with lock:
            seen.append(n)
        return n

    run_pipeline(range(200), note, workers=5)
    assert sorted(seen) == list(range(200))


def test_the_work_runs_on_several_threads_at_once():
    barrier = threading.Barrier(3, timeout=10)
    outcomes = run_pipeline([1, 2, 3], lambda n: barrier.wait() or n, workers=3)
    assert all(o.ok for o in outcomes)


def test_bad_worker_count():
    with pytest.raises(ValueError, match="workers"):
        run_pipeline([1], len, workers=0)
