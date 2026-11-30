import pytest

from procsys import PaymentDeclined, TemporaryError, retry, retry_delays


@pytest.mark.parametrize("base, attempts, expected", [(0.1, 4, [0.1, 0.2, 0.4]), (1, 1, []), (1, 2, [1]), (0.5, 0, []), (2, 5, [2, 4, 8, 16])])
def test_retry_delays(base, attempts, expected):
    assert retry_delays(base, attempts) == expected


def flaky(failures, error=TemporaryError):
    state = {"calls": 0}

    async def operation():
        state["calls"] += 1
        if state["calls"] <= failures:
            raise error("not yet")
        return "done"

    operation.state = state
    return operation


def test_success_first_time_waits_for_nothing(run, waits):
    assert run(retry(flaky(0), sleep=waits)) == ("done", 1)
    assert waits.recorded == []


def test_two_failures_then_success(run, waits):
    operation = flaky(2)
    assert run(retry(operation, attempts=3, base_delay=0.1, sleep=waits)) == ("done", 3)
    assert waits.recorded == [0.1, 0.2] and operation.state["calls"] == 3


def test_it_gives_up_after_the_last_attempt_without_a_last_wait(run, waits):
    operation = flaky(99)
    with pytest.raises(TemporaryError) as caught:
        run(retry(operation, attempts=3, sleep=waits))
    assert caught.value.attempts == 3 and operation.state["calls"] == 3
    assert waits.recorded == [0.1, 0.2]


def test_other_errors_are_not_retried(run, waits):
    operation = flaky(5, error=PaymentDeclined)
    with pytest.raises(PaymentDeclined):
        run(retry(operation, sleep=waits))
    assert operation.state["calls"] == 1 and waits.recorded == []


def test_attempts_must_be_positive(run):
    with pytest.raises(ValueError):
        run(retry(flaky(0), attempts=0))
