import tempfile
import unittest
from pathlib import Path

import resources as r


class ClassManagerTest(unittest.TestCase):
    def test_normal_block(self):
        events = []
        with r.ManagedResource("x", events) as res:
            events.append("work")
            self.assertEqual(res.name, "x")
        self.assertEqual(events, ["open x", "work", "close x"])

    def test_cleanup_runs_when_an_error_happens(self):
        events = []
        with self.assertRaises(ValueError):
            with r.ManagedResource("x", events):
                raise ValueError("boom")
        self.assertEqual(events, ["open x", "close x (after ValueError)"])

    def test_the_error_can_be_swallowed(self):
        events = []
        with r.ManagedResource("x", events, suppress_errors=True):
            raise ValueError("boom")
        self.assertEqual(events[-1], "close x (after ValueError)")

    def test_cleanup_runs_even_on_return_inside_the_block(self):
        events = []

        def work():
            with r.ManagedResource("x", events):
                return "early"

        self.assertEqual(work(), "early")
        self.assertEqual(events, ["open x", "close x"])


class GeneratorManagerTest(unittest.TestCase):
    def test_opened_normal_and_failing(self):
        events = []
        with r.opened("f", events) as name:
            self.assertEqual(name, "f")
        with self.assertRaises(KeyError):
            with r.opened("g", events):
                raise KeyError("k")
        self.assertEqual(events, ["open f", "close f", "open g", "close g"])

    def test_timer_records_even_when_the_block_fails(self):
        ticks, results = iter([1.0, 4.0]), []
        with self.assertRaises(RuntimeError):
            with r.timer(lambda: next(ticks), results):
                raise RuntimeError("x")
        self.assertEqual(results, [3.0])

    def test_ignoring_only_the_named_errors(self):
        with r.ignoring(KeyError, ZeroDivisionError):
            {}["x"]
        with self.assertRaises(ValueError):
            with r.ignoring(KeyError):
                raise ValueError("not ignored")

    def test_capture_output(self):
        self.assertEqual(r.capture_output(print, "a", "b"), "a b\n")

    def test_exit_stack_closes_in_reverse_order(self):
        events = []
        r.open_all(["a", "b"], events)
        self.assertEqual(events, ["open a", "open b", "working with 2", "close b", "close a"])

    def test_exit_stack_with_nothing(self):
        events = []
        r.open_all([], events)
        self.assertEqual(events, ["working with 0"])


class TransactionTest(unittest.TestCase):
    def test_a_good_block_keeps_its_changes(self):
        data = {"n": 1}
        with r.Transaction(data) as d:
            d["n"] = 2
            d["m"] = 3
        self.assertEqual(data, {"n": 2, "m": 3})

    def test_a_failed_block_is_undone(self):
        data = {"n": 1}
        with self.assertRaises(RuntimeError):
            with r.Transaction(data) as d:
                d["n"] = 99
                del d["n"]
                d["new"] = True
                raise RuntimeError("fail")
        self.assertEqual(data, {"n": 1})

    def test_the_error_is_not_hidden(self):
        with self.assertRaises(ZeroDivisionError):
            with r.Transaction({}):
                1 / 0

    def test_it_is_the_same_dict_object(self):
        data = {}
        with r.Transaction(data) as d:
            self.assertIs(d, data)


class PoolTest(unittest.TestCase):
    def test_acquire_and_release(self):
        pool = r.Pool(2)
        with pool.acquire() as c:
            self.assertEqual(c, 1)
            self.assertEqual((pool.free, pool.in_use), ([2], [1]))
        self.assertEqual((pool.free, pool.in_use), ([2, 1], []))

    def test_exhausted(self):
        pool = r.Pool(1)
        with pool.acquire():
            with self.assertRaisesRegex(RuntimeError, "no free"):
                with pool.acquire():
                    pass

    def test_released_after_an_error(self):
        pool = r.Pool(1)
        with self.assertRaises(ValueError):
            with pool.acquire():
                raise ValueError("x")
        self.assertEqual((pool.free, pool.in_use), ([1], []))

    def test_a_failed_acquire_leaves_the_pool_alone(self):
        pool = r.Pool(0)
        with self.assertRaises(RuntimeError):
            with pool.acquire():
                pass
        self.assertEqual((pool.free, pool.in_use), ([], []))


class SafeWriteTest(unittest.TestCase):
    def setUp(self):
        self._folder = tempfile.TemporaryDirectory()
        self.addCleanup(self._folder.cleanup)
        self.folder = Path(self._folder.name)
        self.target = self.folder / "out.txt"

    def test_a_good_write_creates_the_file(self):
        with r.safe_write(self.target) as file:
            file.write("hello")
        self.assertEqual(self.target.read_text(), "hello")
        self.assertEqual(sorted(p.name for p in self.folder.iterdir()), ["out.txt"])

    def test_a_failed_write_keeps_the_old_file(self):
        self.target.write_text("old")
        with self.assertRaises(OSError):
            with r.safe_write(self.target) as file:
                file.write("new, but")
                raise OSError("disk full")
        self.assertEqual(self.target.read_text(), "old")
        self.assertEqual(sorted(p.name for p in self.folder.iterdir()), ["out.txt"])

    def test_a_failed_first_write_creates_nothing(self):
        with self.assertRaises(OSError):
            with r.safe_write(self.target):
                raise OSError("x")
        self.assertEqual(list(self.folder.iterdir()), [])

    def test_a_good_write_replaces_the_old_content(self):
        self.target.write_text("old")
        with r.safe_write(self.target) as file:
            file.write("new")
        self.assertEqual(self.target.read_text(), "new")


if __name__ == "__main__":
    unittest.main()
