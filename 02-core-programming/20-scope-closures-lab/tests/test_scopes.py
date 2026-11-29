import unittest

import scopes


class GlobalTest(unittest.TestCase):
    def setUp(self):
        scopes.visits = 0                  # every test starts from a known value

    def test_reading_a_global(self):
        self.assertEqual(scopes.read_global(), 100)

    def test_global_statement_changes_the_module_value(self):
        self.assertEqual(scopes.increment_global(), 1)
        self.assertEqual(scopes.increment_global(), 2)
        self.assertEqual(scopes.visits, 2)

    def test_shadowing_leaves_the_global_alone(self):
        self.assertEqual(scopes.show_shadowing(), (5, 100))
        self.assertEqual(scopes.LIMIT, 100)

    def test_a_local_name_is_not_visible_outside(self):
        scopes.local_stays_local()
        self.assertFalse(hasattr(scopes, "secret"))

    def test_builtin_shadowing_stays_inside_the_function(self):
        self.assertEqual(scopes.builtin_shadow(), "not a function now")
        self.assertEqual(len("abc"), 3)

    def test_legb_lookup(self):
        self.assertEqual(scopes.which_scope(), ("enclosing", 100, 3))


class ClosureTest(unittest.TestCase):
    def test_counter_counts(self):
        tick = scopes.make_counter()
        self.assertEqual([tick(), tick(), tick()], [1, 2, 3])

    def test_counter_start(self):
        self.assertEqual(scopes.make_counter(10)(), 11)

    def test_counters_do_not_share_memory(self):
        a, b = scopes.make_counter(), scopes.make_counter()
        a(); a()
        self.assertEqual(b(), 1)

    def test_multiplier(self):
        self.assertEqual(scopes.make_multiplier(4)(5), 20)

    def test_two_multipliers_are_independent(self):
        double, triple = scopes.make_multiplier(2), scopes.make_multiplier(3)
        self.assertEqual((double(10), triple(10)), (20, 30))

    def test_limiter_counts_down_then_refuses(self):
        limited = scopes.make_limiter(2)
        self.assertEqual([limited(), limited()], [1, 0])
        with self.assertRaises(RuntimeError):
            limited()

    def test_limiter_with_zero_refuses_at_once(self):
        with self.assertRaises(RuntimeError):
            scopes.make_limiter(0)()

    def test_logger_keeps_its_lines(self):
        log = scopes.make_logger("x")
        log("a")
        self.assertEqual(log("b"), ["[x] a", "[x] b"])

    def test_the_closure_cell_holds_the_value(self):
        tick = scopes.make_counter(5)
        tick()
        self.assertEqual(tick.__closure__[0].cell_contents, 6)


class LoopTrapTest(unittest.TestCase):
    def test_the_trap(self):
        self.assertEqual(scopes.wrong_functions(), [2, 2, 2])

    def test_the_fix(self):
        self.assertEqual(scopes.right_functions(), [0, 1, 2])


if __name__ == "__main__":
    unittest.main()
