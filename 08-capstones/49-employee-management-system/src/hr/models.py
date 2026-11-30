"""The Employee record. It is frozen: to change someone you make a NEW record with dataclasses.replace."""
import re
from dataclasses import dataclass
from datetime import date

from .errors import InvalidEmployee

EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


@dataclass(frozen=True)
class Employee:
    id: int | None
    name: str
    email: str
    department: str
    title: str
    salary_cents: int
    hired: date
    manager_id: int | None = None
    terminated: date | None = None

    def __post_init__(self):
        for label in ("name", "department", "title"):
            value = getattr(self, label)
            if not isinstance(value, str) or not value.strip():
                raise InvalidEmployee(f"{label} must not be blank")
        if not isinstance(self.email, str) or not EMAIL.match(self.email):
            raise InvalidEmployee(f"{self.email!r} is not an email address")
        if isinstance(self.salary_cents, bool) or not isinstance(self.salary_cents, int) or self.salary_cents <= 0:
            raise InvalidEmployee("salary must be a whole number of cents above zero")
        if not isinstance(self.hired, date):
            raise InvalidEmployee("hired must be a date")
        if self.terminated is not None and self.terminated < self.hired:
            raise InvalidEmployee("an employee cannot leave before being hired")

    @property
    def active(self):
        return self.terminated is None

    def to_dict(self):
        data = dict(self.__dict__)
        data["hired"] = self.hired.isoformat()
        data["terminated"] = self.terminated.isoformat() if self.terminated else None
        return data

    @classmethod
    def from_dict(cls, data):
        data = dict(data)
        data["hired"] = date.fromisoformat(data["hired"])
        data["terminated"] = date.fromisoformat(data["terminated"]) if data.get("terminated") else None
        return cls(**data)
