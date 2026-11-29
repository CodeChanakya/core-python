import contextlib
import io
import json
import re
import tempfile
import unittest
from datetime import date
from pathlib import Path

from tracker import cli
from tracker.tasks import Priority, StoreError, Task, TaskNotFound, TaskStore

TODAY = date(2026, 3, 2)


class CliCase(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "tasks.json"

    def run_cli(self, *words, with_file=True):
        out, err = io.StringIO(), io.StringIO()
        argv = (["--file", str(self.path)] if with_file else []) + list(words)
        code = cli.main(argv, today=TODAY, out=out, err=err)
        return code, out.getvalue(), err.getvalue()

    def add_samples(self):
        self.run_cli("add", "Buy milk")
        self.run_cli("add", "Write report", "-p", "high", "-d", "2026-03-10", "-t", "work", "-t", "Urgent")
        self.run_cli("add", "Call bank", "-d", "2026-02-20")
        self.run_cli("add", "Plan trip", "-p", "low", "-d", "2026-04-01", "-t", "work")


class AddTest(CliCase):
    def test_add_prints_and_numbers(self):
        self.assertEqual(self.run_cli("add", "Buy", "milk"), (0, "Added task 1: Buy milk\n", ""))
        self.assertEqual(self.run_cli("add", "Second")[1], "Added task 2: Second\n")

    def test_options_are_stored(self):
        self.run_cli("add", "Report", "--priority", "high", "--due", "2026-03-10", "-t", "work", "-t", "WORK", "-t", "Urgent")
        task = TaskStore(self.path).get(1)
        self.assertEqual((task.priority, task.due, task.tags), (Priority.HIGH, date(2026, 3, 10), ["work", "urgent"]))
        self.assertEqual(task.created, TODAY)

    def test_defaults(self):
        self.run_cli("add", "Plain")
        task = TaskStore(self.path).get(1)
        self.assertEqual((task.priority, task.due, task.tags, task.done), (Priority.MEDIUM, None, [], False))

    def test_tasks_survive_between_runs(self):
        self.run_cli("add", "One")
        self.run_cli("add", "Two")
        self.assertEqual(len(TaskStore(self.path).tasks), 2)

    def test_wrong_usage_exits_with_two_and_saves_nothing(self):
        for words in [("add",), ("add", ""), ("add", "X", "--priority", "urgent"), ("add", "X", "--due", "2026-13-01"),
                      ("add", "X", "--due", "tomorrow"), ("add", "X", "--nonsense")]:
            code, out, err = self.run_cli(*words)
            self.assertEqual((code, out), (2, ""), words)
            self.assertTrue(err.startswith("tracker: error:"), words)
        self.assertFalse(self.path.exists())

    def test_the_date_message_is_ours(self):
        _, _, err = self.run_cli("add", "X", "--due", "2026-13-01")
        self.assertIn("'2026-13-01' is not a date (use YYYY-MM-DD)", err)

    def test_past_due_date_warns_but_still_adds(self):
        code, out, err = self.run_cli("add", "Late", "--due", "2026-01-01")
        self.assertEqual((code, out), (0, "Added task 1: Late\n"))
        self.assertEqual(err, "WARNING: due date 2026-01-01 is already in the past\n")

    def test_today_is_not_in_the_past(self):
        self.assertEqual(self.run_cli("add", "Now", "--due", "2026-03-02")[2], "")

    def test_quiet_hides_warnings(self):
        self.assertEqual(self.run_cli("-q", "add", "Late", "--due", "2026-01-01")[2], "")


class ListTest(CliCase):
    def setUp(self):
        super().setUp()
        self.add_samples()

    def titles(self, *words):
        code, out, _ = self.run_cli("list", *words)
        self.assertEqual(code, 0)
        if out == "No tasks.\n":
            return []
        pattern = re.compile(r"\s*\d+ \[.\] \S+\s+\S+\s+(.*?)(?: #\S+)*(?:  OVERDUE)?$")
        return [pattern.match(line).group(1) for line in out.splitlines()]

    def test_default_is_open_in_id_order(self):
        self.assertEqual(self.titles(), ["Buy milk", "Write report", "Call bank", "Plan trip"])

    def test_line_format(self):
        lines = self.run_cli("list")[1].splitlines()
        self.assertEqual(lines[1], "  2 [ ] high   2026-03-10 Write report #work #urgent")
        self.assertEqual(lines[2], "  3 [ ] medium 2026-02-20 Call bank  OVERDUE")
        self.assertEqual(lines[0], "  1 [ ] medium -          Buy milk")

    def test_sort_by_due_puts_missing_dates_last(self):
        self.assertEqual(self.titles("--sort", "due"), ["Call bank", "Write report", "Plan trip", "Buy milk"])

    def test_sort_by_priority_keeps_id_order_within_a_priority(self):
        self.assertEqual(self.titles("--sort", "priority"), ["Write report", "Buy milk", "Call bank", "Plan trip"])

    def test_filters(self):
        self.assertEqual(self.titles("--tag", "WORK"), ["Write report", "Plan trip"])
        self.assertEqual(self.titles("--priority", "low"), ["Plan trip"])
        self.assertEqual(self.titles("--tag", "work", "--priority", "high"), ["Write report"])
        self.assertEqual(self.titles("--overdue"), ["Call bank"])

    def test_status(self):
        self.run_cli("done", "1")
        self.assertEqual(self.titles("--status", "done"), ["Buy milk"])
        self.assertEqual(len(self.titles("--status", "all")), 4)
        self.assertNotIn("Buy milk", self.titles())

    def test_a_done_task_is_never_overdue(self):
        self.run_cli("done", "3")
        self.assertEqual(self.titles("--overdue"), [])

    def test_nothing_found(self):
        self.assertEqual(self.run_cli("list", "--tag", "nope"), (0, "No tasks.\n", ""))

    def test_empty_file(self):
        self.path.unlink()
        self.assertEqual(self.run_cli("list")[1], "No tasks.\n")

    def test_bad_choices(self):
        for words in [("--status", "later"), ("--sort", "name"), ("--priority", "urgent")]:
            self.assertEqual(self.run_cli("list", *words)[0], 2)


class OtherCommandsTest(CliCase):
    def setUp(self):
        super().setUp()
        self.add_samples()

    def test_done(self):
        self.assertEqual(self.run_cli("done", "1"), (0, "Task 1 marked done\n", ""))
        self.assertEqual(self.run_cli("done", "1"), (0, "Task 1 was already done\n", ""))

    def test_remove_and_ids_are_not_reused(self):
        self.assertEqual(self.run_cli("remove", "4")[1], "Removed task 4: Plan trip\n")
        self.assertEqual(self.run_cli("add", "New")[1], "Added task 5: New\n")

    def test_missing_ids_exit_with_one(self):
        for command in ("done", "remove", "show"):
            code, out, err = self.run_cli(command, "99")
            self.assertEqual((code, out, err), (1, "", "error: no task with id 99\n"), command)

    def test_bad_ids_exit_with_two(self):
        for command in ("done", "remove", "show"):
            for bad in ("abc", "0", "-3", "1.5"):
                self.assertEqual(self.run_cli(command, bad)[0], 2, (command, bad))
            self.assertEqual(self.run_cli(command)[0], 2)

    def test_show(self):
        out = self.run_cli("show", "2")[1]
        self.assertEqual(out.splitlines(), [
            "Task 2: Write report", "  status   : open", "  priority : high", "  due      : 2026-03-10",
            "  created  : 2026-03-02", "  tags     : work, urgent"])
        self.assertIn("(overdue)", self.run_cli("show", "3")[1])
        self.assertIn("due      : not set", self.run_cli("show", "1")[1])
        self.assertIn("tags     : none", self.run_cli("show", "1")[1])

    def test_stats(self):
        self.run_cli("done", "1")
        self.assertEqual(self.run_cli("stats")[1].splitlines(), [
            "Tasks: 4 (3 open, 1 done)", "Overdue: 1", "Open by priority: high 1, medium 1, low 1"])

    def test_stats_when_empty(self):
        self.path.unlink()
        self.assertEqual(self.run_cli("stats")[1].splitlines()[0], "Tasks: 0 (0 open, 0 done)")


class GlobalOptionsTest(CliCase):
    def test_version(self):
        self.assertEqual(self.run_cli("--version", with_file=False), (0, "tracker 1.0\n", ""))

    def test_help(self):
        code, out, _ = self.run_cli("--help", with_file=False)
        self.assertEqual(code, 0)
        self.assertTrue(out.startswith("usage: tracker"))
        self.assertIn("add", out)

    def test_a_subcommand_has_its_own_help(self):
        code, out, _ = self.run_cli("add", "--help")
        self.assertEqual(code, 0)
        self.assertIn("--priority", out)

    def test_no_command_and_unknown_command(self):
        self.assertEqual(self.run_cli(with_file=False)[0], 2)
        self.assertEqual(self.run_cli("frobnicate")[0], 2)

    def test_verbose_and_quiet_cannot_be_combined(self):
        self.assertEqual(self.run_cli("-v", "-q", "list")[0], 2)

    def test_logging_levels(self):
        self.run_cli("add", "One")
        quiet_default = self.run_cli("done", "1")[2]
        self.assertEqual(quiet_default, "")
        info = self.run_cli("-v", "add", "Two")[2]
        self.assertEqual(info.splitlines(), ["INFO: saved 2 task(s)", "INFO: added task 2"])
        debug = self.run_cli("-vv", "list")[2]
        self.assertIn("DEBUG: loaded 2 task(s)", debug)
        self.assertEqual(self.run_cli("-q", "list")[2], "")

    def test_each_run_starts_with_fresh_logging(self):
        self.run_cli("-vv", "list")
        self.assertEqual(self.run_cli("list")[2], "")

    def test_the_file_option_creates_missing_folders(self):
        nested = self.path.parent / "a" / "b" / "t.json"
        self.assertEqual(cli.main(["--file", str(nested), "add", "X"], today=TODAY, out=io.StringIO(), err=io.StringIO()), 0)
        self.assertTrue(nested.exists())

    def test_main_returns_a_number_and_never_exits(self):
        self.assertIsInstance(self.run_cli("list")[0], int)

    def test_streams_are_looked_up_when_main_runs(self):
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            code = cli.main(["--file", str(self.path), "--version"])
        self.assertEqual((code, buffer.getvalue()), (0, "tracker 1.0\n"))

    def test_without_a_given_date_today_is_used(self):
        self.assertEqual(cli.main(["--file", str(self.path), "list"], out=io.StringIO(), err=io.StringIO()), 0)


class StoreTest(CliCase):
    def test_a_damaged_file_gives_exit_one_and_is_left_alone(self):
        for text in ["this is not JSON", "[]", '{"next_id": 1}', '{"next_id": 1, "tasks": [{"id": 1}]}',
                     json.dumps({"next_id": 2, "tasks": [{"id": 1, "title": "x", "priority": "urgent", "created": "2026-03-02",
                                                         "due": None, "tags": [], "done": False}]})]:
            self.path.write_text(text, encoding="utf-8")
            code, out, err = self.run_cli("list")
            self.assertEqual((code, out, err), (1, "", "error: the tasks file is damaged or unreadable\n"), text)
            self.assertEqual(self.path.read_text(encoding="utf-8"), text)

    def test_no_temporary_file_is_left(self):
        self.run_cli("add", "X")
        self.assertEqual(sorted(p.name for p in self.path.parent.iterdir()), ["tasks.json"])

    def test_store_errors_and_missing_tasks(self):
        self.path.write_text("{", encoding="utf-8")
        with self.assertRaises(StoreError):
            TaskStore(self.path)
        with self.assertRaises(TaskNotFound):
            TaskStore(self.path.with_name("other.json")).get(1)

    def test_round_trip_of_a_task(self):
        task = Task(3, "T", Priority.LOW, date(2026, 1, 1), date(2026, 2, 2), ["a"], True)
        self.assertEqual(Task.from_dict(task.to_dict()), task)

    def test_priority_rank(self):
        self.assertEqual([p.value for p in sorted(Priority, key=lambda p: p.rank)], ["high", "medium", "low"])


if __name__ == "__main__":
    unittest.main()
