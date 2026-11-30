class HRError(Exception):
    """Base class of every error this package raises on purpose."""


class InvalidEmployee(HRError):
    """A field that breaks a rule (blank name, bad email, a hire date in the future, a manager loop...)."""


class EmployeeNotFound(HRError):
    def __init__(self, employee_id):
        super().__init__(f"no employee with id {employee_id}")
        self.employee_id = employee_id


class DuplicateEmail(HRError):
    def __init__(self, email):
        super().__init__(f"{email} is already used")
        self.email = email


class HasReports(HRError):
    def __init__(self, employee_id, names):
        super().__init__(f"employee {employee_id} still has reports: {', '.join(names)}")
        self.employee_id = employee_id


class AlreadyTerminated(HRError):
    def __init__(self, employee_id):
        super().__init__(f"employee {employee_id} has already left")
        self.employee_id = employee_id
