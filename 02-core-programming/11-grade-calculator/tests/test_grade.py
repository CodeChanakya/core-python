import unittest

from grade import check_marks, grade_point, has_passed, letter_grade, result_text


class LetterGradeTest(unittest.TestCase):
    def test_every_boundary_and_the_mark_just_below_it(self):
        cases = [(100, "A"), (90, "A"), (89, "B"), (75, "B"), (74, "C"),
                 (60, "C"), (59, "D"), (40, "D"), (39, "F"), (0, "F")]
        for marks, letter in cases:
            self.assertEqual(letter_grade(marks), letter, marks)

    def test_marks_out_of_range_are_refused(self):
        for marks in (-1, 101, 1000):
            with self.assertRaises(ValueError, msg=marks):
                letter_grade(marks)

    def test_the_message_says_what_was_wrong(self):
        with self.assertRaisesRegex(ValueError, "between 0 and 100, not 105"):
            check_marks(105)

    def test_decimal_marks_work_too(self):
        self.assertEqual(letter_grade(89.5), "B")


class GradePointTest(unittest.TestCase):
    def test_each_letter(self):
        self.assertEqual([grade_point(g) for g in "ABCDF"], [10, 8, 6, 4, 0])

    def test_unknown_letter(self):
        with self.assertRaises(ValueError):
            grade_point("Z")

    def test_lower_case_is_not_a_grade(self):
        with self.assertRaises(ValueError):
            grade_point("a")


class HasPassedTest(unittest.TestCase):
    def test_enough_of_both(self):
        self.assertTrue(has_passed(40, 75))

    def test_one_mark_short(self):
        self.assertFalse(has_passed(39, 100))

    def test_one_percent_of_attendance_short(self):
        self.assertFalse(has_passed(100, 74))

    def test_both_short(self):
        self.assertFalse(has_passed(10, 10))

    def test_bad_marks_are_refused_not_failed(self):
        with self.assertRaises(ValueError):
            has_passed(120, 90)


class ResultTextTest(unittest.TestCase):
    def test_pass(self):
        self.assertEqual(result_text(80, 90), "B (8) - Pass")

    def test_fail_on_marks(self):
        self.assertEqual(result_text(30, 90), "F (0) - Fail")

    def test_fail_on_attendance_says_so(self):
        self.assertEqual(result_text(88, 60), "B (8) - Fail (attendance too low)")

    def test_a_failing_mark_with_low_attendance_does_not_blame_attendance(self):
        self.assertEqual(result_text(30, 60), "F (0) - Fail")


if __name__ == "__main__":
    unittest.main()
