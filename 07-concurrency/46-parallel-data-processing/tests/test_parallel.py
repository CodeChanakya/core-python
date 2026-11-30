"""These tests start real processes. The `pool` fixture (conftest.py) is shared by the whole file."""
import multiprocessing
import os
import pickle

import pytest

from pardata import tasks
from pardata.corpus import make_corpus
from pardata.mapreduce import make_pool, parallel_prime_count, parallel_word_count, serial_word_count


@pytest.fixture(scope="module")
def corpus():
    return make_corpus(30, 200)


def test_parallel_word_count_equals_serial(pool, corpus):
    assert parallel_word_count(corpus, pool, chunk_size=4) == serial_word_count(corpus)


@pytest.mark.parametrize("chunk_size", [1, 2, 7, 30, 1000])
def test_any_chunk_size_gives_the_same_answer(pool, corpus, chunk_size):
    assert parallel_word_count(corpus, pool, chunk_size=chunk_size) == serial_word_count(corpus)


def test_no_documents(pool):
    assert parallel_word_count([], pool) == {}


@pytest.mark.parametrize("parts", [1, 3, 8, 50])
def test_parallel_primes_equal_the_known_answer(pool, parts):
    assert parallel_prime_count(10_000, pool, parts=parts) == 1229


def test_map_keeps_the_order_of_its_input(pool):
    assert list(pool.map(tasks.square_unless_three, [5, 1, 4, 2])) == [25, 1, 16, 4]


def test_the_work_runs_in_other_processes(pool):
    pids = set(pool.map(tasks.pid_of, range(12)))
    assert os.getpid() not in pids
    assert 1 <= len(pids) <= 2


def test_an_error_in_a_child_reaches_the_parent_and_the_pool_survives(pool):
    with pytest.raises(ValueError, match="three is not allowed"):
        list(pool.map(tasks.square_unless_three, range(6)))
    assert list(pool.map(tasks.square_unless_three, [1, 2])) == [1, 4]


def test_a_child_has_its_own_copy_of_every_global():
    tasks.REMEMBERED.clear()
    with make_pool(1) as single:
        assert [single.submit(tasks.remember, item).result() for item in "abc"] == [1, 2, 3]
    assert tasks.REMEMBERED == []                         # the parent's list was never touched


def test_arguments_are_copies():
    data = [1, 2, 3]
    with make_pool(1) as single:
        single.submit(data.append, 4).result()
    assert data == [1, 2, 3]


def test_a_lambda_cannot_be_sent_to_a_process(pool):
    with pytest.raises((pickle.PicklingError, AttributeError)):
        pool.submit(lambda n: n, 1).result()


def test_what_can_and_cannot_be_pickled():
    assert pickle.loads(pickle.dumps({"a": [1, 2], "b": (3, 4.5)})) == {"a": [1, 2], "b": (3, 4.5)}
    with pytest.raises((pickle.PicklingError, AttributeError, TypeError)):
        pickle.dumps(lambda: None)
    with pytest.raises(TypeError):
        pickle.dumps(open(os.devnull))


def test_a_shared_counter_with_a_lock_is_exact():
    context = multiprocessing.get_context("spawn")
    counter = context.Value("i", 0)
    workers = [context.Process(target=tasks.bump, args=(counter, 200)) for _ in range(4)]
    for worker in workers:
        worker.start()
    for worker in workers:
        worker.join(timeout=120)
        assert worker.exitcode == 0
    assert counter.value == 800


def test_two_processes_really_run_at_the_same_time():
    """Both children must be at the barrier together for either to pass it. One at a time would time out."""
    barrier = multiprocessing.get_context("spawn").Barrier(2, timeout=60)
    with make_pool(2, initializer=tasks.init_worker, initargs=(barrier,)) as meeting:
        first, second = meeting.submit(tasks.meet, 1), meeting.submit(tasks.meet, 2)
        assert first.result(timeout=120) != second.result(timeout=120)


def test_bad_pool_size():
    with pytest.raises(ValueError, match="at least 1"):
        make_pool(0)
