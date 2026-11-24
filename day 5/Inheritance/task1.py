class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)  # Parent nu __init__ call 
        self.course = course

    def study(self):
        print(f"{self.name} is studying {self.course}")
        print(f"{self.name} age is {self.age}")
s1 = Student("Hida", 20, "Python")
s1.study()
