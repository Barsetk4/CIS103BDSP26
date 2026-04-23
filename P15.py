import datetime

class Employee:
    num_of_emps = 0
    raise_amt = 1.04

    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.email = first + '.' + last + '@email.com'
        self.pay = pay

        Employee.num_of_emps += 1

    def fullname(self):
        return '{} {}'.format(self.first, self.last)

    def apply_raise(self):
        self.pay = int(self.pay * self.raise_amt)

    def set_raise_amt(cls, amount):
        cls.raise_amt = amount

    def from_string(cls, emp_str):
        first, last, pay = emp_str.split('-')
        return cls(first, last, pay)


    def is_workday(day):
        if day.weekday() == 5 or day.weekday() == 6:
            return False
        return True



class Developer(Employee):
    raise_amt = 1.10

    def __init__(self, first, last, pay, prog_lang):
        super().__init__(first, last, pay)
        self.prog_lang = prog_lang


class Manager(Employee):
    def __init__(self, first, last, pay, employees=None):
        super().__init__(first, last, pay)
        if employees is None:
            self.employees = []
        else:
            self.employees = employees

    def add_emp(self, emp):
        if emp not in self.employees:
            self.employees.append(emp)

    def remove_emp(self, emp):
        if emp in self.employees:
            self.employees.remove(emp)

    def print_emps(self):
        if not self.employees:
            print(f"→ {self.fullname()} has no employees under supervision.")
        else:
            print(f"→ Employees under {self.fullname()}:")
            for emp in self.employees:
               print(f" - {emp.fullname()}")



emp_1 = Employee('Corey', 'Schafer', 50000)
emp_2 = Employee('Test', 'Employee', 60000)

dev_1 = Developer('Corey', 'Schafer', 50000, 'Python')
dev_2 = Developer('Test', 'Employee', 60000, 'Java')

mgr_1 = Manager('Sue', 'Smith', 90000, [dev_1])
mgr_2 = Manager('Jane', 'Doe', 95000)

mgr_2.add_emp(dev_2)
mgr_2.add_emp(emp_1)

print("=== Developer Info ===")
print(dev_1.fullname())
print(f"Email: {dev_1.email}")
print(f"Programming Language: {dev_1.prog_lang}")
print(f"Initial pay: ${dev_1.pay}")
dev_1.apply_raise()
print(f"Pay after raise: ${dev_1.pay}\n")

print("=== Manager Info ===")
print(mgr_1.fullname())
mgr_1.print_emps()

print("\nAfter adding/removing:")
mgr_1.add_emp(dev_2)
mgr_1.print_emps()

mgr_1.remove_emp(dev_1)
mgr_1.print_emps()

print(f"\nTotal employees created: {Employee.num_of_emps}")

my_date = datetime.date(2016, 7, 10) # Sunday
print(f"Is {my_date} a workday? {Employee.is_workday(my_date)}")
