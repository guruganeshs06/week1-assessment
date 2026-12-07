
import csv

# Bonus function
def bonus(salary, rate=0.1, *extras, **options):
    result = salary * rate + sum(extras)
    if "cap" in options:
        result = min(result, options["cap"])
    return result


# Employee and Manager classes
class InvalidSalaryError(Exception):
    pass


class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Name: {self.name}, Salary: {self.salary}"


class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return f"Manager: {self.name}, Team size: {self.team_size}"


# Exception handling
try:
    emp = Employee("Test", -500)
except InvalidSalaryError as error:
    print("Error:", error)
finally:
    print("Transaction finished")


# Read CSV
employees = []

with open("employees.csv", "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)
    for row in reader:
        row["salary"] = int(row["salary"])
        employees.append(row)


# List comprehension
above_50000 = [
    emp["name"] for emp in employees if emp["salary"] > 50000
]
print("Above 50000:", above_50000)


# Map and lambda
new_salaries = list(
    map(lambda emp: emp["salary"] * 1.10, employees)
)


# Filter Chennai employees
chennai = list(
    filter(lambda emp: emp["city"] == "Chennai", employees)
)
print("Chennai:", [emp["name"] for emp in chennai])


# For loop with continue and break
for emp in employees:
    if emp["salary"] == 0:
        continue
    if emp["salary"] > 85000:
        break
