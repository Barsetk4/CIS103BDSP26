import datetime

class Employee:
    num_of_emps = 0
    raise_amt = 1.04

    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first + '.' + last + '@company.com'
        Employee.num_of_emps += 1

    def apply_raise(self):
        self.pay = int(self.pay * self.raise_amt)

    @classmethod
    def set_raise_amt(cls, amount):
        cls.raise_amt = amount

    @classmethod
    def from_string(cls, emp_str):
        first, last, pay = emp_str.split('-')
        return cls(first, last, pay)

    @staticmethod
    def is_workday(day):
        # 5 is Saturday, 6 is Sunday
        if day.weekday() == 5 or day.weekday() == 6:
            return False
        return True

# --- Testing the Code ---

emp_1 = Employee('Corey', 'Schafer', 50000)
emp_2 = Employee('Test', 'Employee', 60000)

print(f"Number of employees: {Employee.num_of_emps}")

Employee.set_raise_amt(1.05)
print(f"New raise amount: {Employee.raise_amt}")

emp_str_1 = 'John-Doe-70000'
new_emp_1 = Employee.from_string(emp_str_1)

# Fixed: Added the 'f' prefix here
print(f"new Employee Email: {new_emp_1.email}")

my_date = datetime.date(2026, 3, 17)
print(f"Is {my_date} a workday? {Employee.is_workday(my_date)}")
