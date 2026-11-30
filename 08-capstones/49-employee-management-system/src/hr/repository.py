"""Two stores with the same five methods: add, get, save, delete, all. The service does not care which one it has."""
import json
import os
import tempfile
from dataclasses import replace
from pathlib import Path

from .errors import EmployeeNotFound
from .models import Employee


class InMemoryRepository:
    def __init__(self):
        self._rows = {}
        self._next_id = 1

    def add(self, employee):
        """Store a NEW employee, give them the next id, and return the stored record."""
        stored = replace(employee, id=self._next_id)
        self._rows[stored.id] = stored
        self._next_id += 1
        return stored

    def get(self, employee_id):
        try:
            return self._rows[employee_id]
        except KeyError:
            raise EmployeeNotFound(employee_id) from None

    def save(self, employee):
        """Replace an existing record."""
        self.get(employee.id)
        self._rows[employee.id] = employee
        return employee

    def delete(self, employee_id):
        self.get(employee_id)
        del self._rows[employee_id]

    def all(self):
        return [self._rows[key] for key in sorted(self._rows)]


class JsonRepository(InMemoryRepository):
    """The same, kept in a JSON file. Every change rewrites the file, through a temporary file, so it is never half written."""

    def __init__(self, path):
        super().__init__()
        self.path = Path(path)
        if self.path.exists():
            data = json.loads(self.path.read_text(encoding="utf-8"))
            self._rows = {row["id"]: Employee.from_dict(row) for row in data["employees"]}
            self._next_id = data["next_id"]

    def _write(self):
        payload = {"next_id": self._next_id, "employees": [employee.to_dict() for employee in self.all()]}
        descriptor, temporary = tempfile.mkstemp(dir=self.path.parent, prefix=self.path.name, suffix=".tmp")
        try:
            with os.fdopen(descriptor, "w", encoding="utf-8") as handle:
                json.dump(payload, handle, indent=2)
                handle.flush()
                os.fsync(handle.fileno())
            os.replace(temporary, self.path)          # one step: the file is the old one or the new one, never in between
        except BaseException:
            Path(temporary).unlink(missing_ok=True)
            raise

    def add(self, employee):
        stored = super().add(employee)
        self._write()
        return stored

    def save(self, employee):
        stored = super().save(employee)
        self._write()
        return stored

    def delete(self, employee_id):
        super().delete(employee_id)
        self._write()
