"""hr: employee records with CRUD, dates and an org chart."""
from .errors import (AlreadyTerminated, DuplicateEmail, EmployeeNotFound, HasReports, HRError, InvalidEmployee)
from .models import Employee
from .repository import InMemoryRepository, JsonRepository
from .service import EmployeeService

__all__ = ["Employee", "EmployeeService", "InMemoryRepository", "JsonRepository", "HRError", "InvalidEmployee",
           "EmployeeNotFound", "DuplicateEmail", "HasReports", "AlreadyTerminated"]
