class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary  # private

    def get_salary(self):
        return self.__salary

    def set_salary(self, new_salary):
        if new_salary > self.__salary:
            self.__salary = new_salary
            print(f"Salary increased to {new_salary}")
        else:
            print(f"Invalid! Salary can only increase. Current: {self.__salary}")

emp = Employee("Aarav", 50000)
print("old salary:",emp.get_salary())
emp.set_salary(60000)  # valid increase
emp.set_salary(40000)  # invalid decrease
print("new salary:",emp.get_salary())
