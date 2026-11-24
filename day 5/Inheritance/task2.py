#(Overriding + super)
class Employee:
    def calculate_salary(self):
        return 50000  # fixed base salary

class Developer(Employee):
    def calculate_salary(self):
        return super().calculate_salary() + 20000  # base + dev bonus

class Designer(Employee):
    def calculate_salary(self):
        return super().calculate_salary() + 10000  # base + design bonus

dev = Developer()
des = Designer()
sal=Employee()
print("fix salary:",sal.calculate_salary()) #50000
print("Developer Salary:", dev.calculate_salary())  # 70000
print("Designer Salary:", des.calculate_salary())   # 60000