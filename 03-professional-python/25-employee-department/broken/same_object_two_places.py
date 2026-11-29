class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

asha = Employee("Asha", 90000)
engineering = [asha]
project_team = [asha]          # the same object, not a copy

project_team[0].salary += 5000
print("Engineering sees:", engineering[0].salary)
print("Project team sees:", project_team[0].salary)
print("One object or two?", engineering[0] is project_team[0])
