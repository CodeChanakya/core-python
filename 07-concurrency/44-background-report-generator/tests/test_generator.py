import threading

import pytest

from reports.generator import Result, generate_all
from reports.report import REGIONS, build_report


def test_the_pool_gives_the_same_answers_as_a_loop():
    assert [r.report for r in generate_all(REGIONS, workers=3)] == [build_report(r) for r in REGIONS]


@pytest.mark.parametrize("workers", [1, 2, 6, 20])
def test_any_number_of_workers_gives_the_same_answers(workers):
    assert [r.region for r in generate_all(REGIONS, workers=workers)] == REGIONS


def test_results_keep_the_order_asked_for_even_when_finishing_in_reverse():
    gates = [threading.Event() for _ in REGIONS]
    finished = []

    def reverse(region):
        index = REGIONS.index(region)
        if index + 1 < len(REGIONS):
            assert gates[index + 1].wait(timeout=10)
        finished.append(region)
        gates[index].set()
        return build_report(region)

    results = generate_all(REGIONS, workers=len(REGIONS), build=reverse)
    assert finished == REGIONS[::-1]
    assert [r.region for r in results] == REGIONS


def test_the_work_really_runs_at_the_same_time():
    """Three jobs wait for each other at a barrier. On one thread at a time this could never pass."""
    barrier = threading.Barrier(3, timeout=10)

    def meet(region):
        barrier.wait()
        return build_report(region)

    results = generate_all(["East", "North", "West"], workers=3, build=meet)
    assert all(r.ok for r in results)


def test_one_worker_means_one_at_a_time():
    running, most = 0, 0
    lock = threading.Lock()

    def watch(region):
        nonlocal running, most
        with lock:
            running += 1
            most = max(most, running)
        report = build_report(region)
        with lock:
            running -= 1
        return report

    generate_all(REGIONS, workers=1, build=watch)
    assert most == 1


def test_an_error_becomes_a_result_and_the_others_survive():
    results = generate_all(["North", "Atlantis", "South"], workers=2)
    assert [r.ok for r in results] == [True, False, True]
    assert results[1] == Result("Atlantis", None, "ValueError: unknown region 'Atlantis'")
    assert results[0].report.region == "North"


def test_progress_is_reported_on_the_calling_thread():
    calls = []
    generate_all(REGIONS, workers=3, on_done=lambda result, done, total: calls.append((threading.current_thread(), done, total)))
    assert [(done, total) for _, done, total in calls] == [(n, 6) for n in range(1, 7)]
    assert {thread for thread, _, _ in calls} == {threading.current_thread()}


def test_pool_threads_are_named_and_gone_afterwards():
    names = set()
    generate_all(["East", "West"], workers=2, build=lambda r: names.add(threading.current_thread().name) or build_report(r))
    assert names and all(name.startswith("report") for name in names)
    assert not [t for t in threading.enumerate() if t.name.startswith("report")]


def test_no_regions():
    assert generate_all([]) == []


def test_bad_arguments():
    with pytest.raises(ValueError, match="workers"):
        generate_all(REGIONS, workers=0)
    with pytest.raises(ValueError, match="only once"):
        generate_all(["East", "East"])
