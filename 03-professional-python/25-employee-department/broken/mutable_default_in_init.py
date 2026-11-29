class Department:
    def __init__(self, name, employees=[]):
        self.name = name
        self.employees = employees

sales = Department("Sales")
hr = Department("HR")
sales.employees.append("Dev")
print("Sales:", sales.employees)
print("HR   :", hr.employees)
