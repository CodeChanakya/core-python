import unittest

import streams as s


class IteratorTest(unittest.TestCase):
    def test_hand_written_iterator(self):
        self.assertEqual(list(s.Countdown(3)), [3, 2, 1])

    def test_countdown_from_zero_is_empty(self):
        self.assertEqual(list(s.Countdown(0)), [])
        self.assertEqual(list(s.countdown(0)), [])

    def test_generator_gives_the_same_values(self):
        self.assertEqual(list(s.countdown(4)), list(s.Countdown(4)))

    def test_next_and_stopiteration(self):
        gen = s.countdown(1)
        self.assertEqual(next(gen), 1)
        with self.assertRaises(StopIteration):
            next(gen)

    def test_next_with_a_default_instead_of_raising(self):
        self.assertEqual(next(iter([]), "done"), "done")

    def test_a_list_is_iterable_but_not_an_iterator(self):
        with self.assertRaises(TypeError):
            next([1, 2, 3])
        self.assertEqual(next(iter([1, 2, 3])), 1)


class StreamTest(unittest.TestCase):
    def test_count_from(self):
        self.assertEqual(s.take(4, s.count_from(10, 5)), [10, 15, 20, 25])

    def test_count_down_with_a_negative_step(self):
        self.assertEqual(s.take(3, s.count_from(0, -2)), [0, -2, -4])

    def test_fibonacci(self):
        self.assertEqual(s.take(10, s.fibonacci()), [0, 1, 1, 2, 3, 5, 8, 13, 21, 34])

    def test_primes(self):
        self.assertEqual(s.take(10, s.primes()), [2, 3, 5, 7, 11, 13, 17, 19, 23, 29])

    def test_take_zero_and_negative(self):
        self.assertEqual(s.take(0, s.count_from()), [])
        self.assertEqual(s.take(-3, s.count_from()), [])

    def test_take_more_than_a_finite_stream_has(self):
        self.assertEqual(s.take(10, s.countdown(3)), [3, 2, 1])

    def test_the_stream_continues_where_take_stopped(self):
        stream = s.count_from(1)
        self.assertEqual(s.take(2, stream), [1, 2])
        self.assertEqual(s.take(2, stream), [3, 4])    # take stops right after its last value, so nothing is lost


class PipelineTest(unittest.TestCase):
    def test_squares(self):
        self.assertEqual(list(s.squares([1, 2, 3])), [1, 4, 9])

    def test_only(self):
        self.assertEqual(list(s.only(lambda n: n > 2, [1, 2, 3, 4])), [3, 4])

    def test_pipeline(self):
        stream = s.only(lambda n: n % 2 == 1, s.squares(s.count_from(1)))
        self.assertEqual(s.take(4, stream), [1, 9, 25, 49])

    def test_running_total(self):
        self.assertEqual(list(s.running_total([1, 2, 3, 4])), [1, 3, 6, 10])
        self.assertEqual(list(s.running_total([])), [])

    def test_chunks(self):
        self.assertEqual(list(s.chunks([1, 2, 3, 4, 5], 2)), [[1, 2], [3, 4], [5]])
        self.assertEqual(list(s.chunks([], 3)), [])

    def test_chunks_refuses_zero(self):
        with self.assertRaises(ValueError):
            list(s.chunks([1], 0))           # the error appears when the stream is first used

    def test_flatten(self):
        self.assertEqual(list(s.flatten([[1, 2], [], [3]])), [1, 2, 3])
        self.assertEqual(list(s.flatten([])), [])


class LazinessTest(unittest.TestCase):
    def test_nothing_runs_until_asked(self):
        log = []
        stream = s.noisy(s.count_from(1), log)
        self.assertEqual(log, [])
        next(stream)
        self.assertEqual(log, [1])

    def test_take_asks_for_exactly_as_many_as_it_needs(self):
        log = []
        s.take(3, s.noisy(s.count_from(1), log))
        self.assertEqual(log, [1, 2, 3])

    def test_a_generator_is_used_up_after_one_pass(self):
        stream = s.squares([1, 2])
        self.assertEqual(list(stream), [1, 4])
        self.assertEqual(list(stream), [])

    def test_a_generator_expression_is_a_generator(self):
        self.assertEqual(type(n for n in []).__name__, "generator")

    def test_send(self):
        average = s.moving_average()
        self.assertIsNone(next(average))
        self.assertEqual([average.send(v) for v in (10, 20, 60)], [10, 15, 30])


if __name__ == "__main__":
    unittest.main()
