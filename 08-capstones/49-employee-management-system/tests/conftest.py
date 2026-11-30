from datetime import date

import pytest

from hr import EmployeeService, InMemoryRepository, JsonRepository

TODAY = date(2026, 6, 15)


@pytest.fixture(params=["memory", "json"])
def repo(request, tmp_path):
    """Every test that uses `repo` (or `hr`) runs twice: once on each kind of store."""
    return InMemoryRepository() if request.param == "memory" else JsonRepository(tmp_path / "staff.json")


@pytest.fixture
def hr(repo):
    return EmployeeService(repo, today=lambda: TODAY)


@pytest.fixture
def team(hr):
    """CEO (1) -> CTO (2) -> two engineers (3, 4); and a salesperson (5) under the CEO."""
    hr.hire("Meera Rao", "meera@example.com", "Management", "CEO", 2_500_000, hired=date(2015, 3, 1))
    hr.hire("Dev Shah", "dev@example.com", "Engineering", "CTO", 1_800_000, hired=date(2018, 2, 28), manager_id=1)
    hr.hire("Asha Nair", "asha@example.com", "Engineering", "Engineer", 950_000, hired=date(2020, 2, 29), manager_id=2)
    hr.hire("Ravi Iyer", "ravi@example.com", "Engineering", "Tester", 720_000, hired=date(2023, 6, 20), manager_id=2)
    hr.hire("Kiran Das", "kiran@example.com", "Sales", "Account Manager", 680_000, hired=date(2026, 1, 12), manager_id=1)
    return hr
