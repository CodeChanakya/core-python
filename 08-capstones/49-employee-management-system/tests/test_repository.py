"""The same contract, checked on both stores (the `repo` fixture runs each test twice), then what only the file store does."""
import json
from datetime import date

import pytest

from hr import Employee, EmployeeNotFound, EmployeeService, JsonRepository


def person(name="Asha", email="asha@example.com"):
    return Employee(None, name, email, "Eng", "Dev", 100, date(2020, 1, 1))


def test_add_assigns_ids_and_get_returns_the_record(repo):
    first, second = repo.add(person()), repo.add(person("Ravi", "ravi@example.com"))
    assert (first.id, second.id) == (1, 2) and repo.get(2) == second
    assert [employee.id for employee in repo.all()] == [1, 2]


def test_get_save_delete_of_a_missing_id(repo):
    with pytest.raises(EmployeeNotFound):
        repo.get(5)
    with pytest.raises(EmployeeNotFound):
        repo.save(Employee(5, "A", "a@example.com", "E", "D", 1, date(2020, 1, 1)))
    with pytest.raises(EmployeeNotFound):
        repo.delete(5)


def test_save_replaces_and_delete_removes(repo):
    stored = repo.add(person())
    repo.save(Employee(stored.id, "Asha N", stored.email, "Eng", "Dev", 200, stored.hired))
    assert repo.get(1).name == "Asha N"
    repo.delete(1)
    assert repo.all() == []


def test_ids_are_not_reused_after_a_delete(repo):
    repo.add(person())
    repo.delete(1)
    assert repo.add(person()).id == 2


def test_the_file_store_survives_a_restart(tmp_path):
    path = tmp_path / "staff.json"
    first = JsonRepository(path)
    stored = first.add(person())
    first.save(Employee(stored.id, "Asha", stored.email, "Eng", "Lead", 300, stored.hired, terminated=date(2026, 1, 31)))
    again = JsonRepository(path)
    assert again.all() == first.all()
    assert again.get(1).terminated == date(2026, 1, 31)
    assert again.add(person("Ravi", "ravi@example.com")).id == 2


def test_the_file_is_readable_json_with_iso_dates(tmp_path):
    path = tmp_path / "staff.json"
    JsonRepository(path).add(person())
    data = json.loads(path.read_text(encoding="utf-8"))
    assert data["next_id"] == 2 and data["employees"][0]["hired"] == "2020-01-01"


def test_no_temporary_files_are_left_behind(tmp_path):
    path = tmp_path / "staff.json"
    repo = JsonRepository(path)
    repo.add(person())
    repo.save(repo.get(1))
    repo.delete(1)
    assert [entry.name for entry in tmp_path.iterdir()] == ["staff.json"]


def test_a_failed_write_leaves_the_old_file_untouched(tmp_path, monkeypatch):
    path = tmp_path / "staff.json"
    repo = JsonRepository(path)
    repo.add(person())
    good = path.read_text(encoding="utf-8")

    def explode(*args, **kwargs):
        raise OSError("disk full")

    monkeypatch.setattr("hr.repository.json.dump", explode)
    with pytest.raises(OSError, match="disk full"):
        repo.add(person("Ravi", "ravi@example.com"))
    assert path.read_text(encoding="utf-8") == good
    assert [entry.name for entry in tmp_path.iterdir()] == ["staff.json"]


def test_a_damaged_file_is_reported_not_ignored(tmp_path):
    path = tmp_path / "staff.json"
    path.write_text("{ this is not json", encoding="utf-8")
    with pytest.raises(json.JSONDecodeError):
        JsonRepository(path)


def test_a_service_on_a_reopened_file_carries_on(tmp_path):
    path = tmp_path / "staff.json"
    first = EmployeeService(JsonRepository(path), today=lambda: date(2026, 6, 15))
    first.hire("Asha", "asha@example.com", "Eng", "Dev", 100)
    second = EmployeeService(JsonRepository(path), today=lambda: date(2026, 6, 15))
    assert second.hire("Ravi", "ravi@example.com", "Eng", "Dev", 100, manager_id=1).id == 2
