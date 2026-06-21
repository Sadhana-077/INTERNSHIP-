class Person:
    def __init__(self, name):
        self.name = name

class Student(Person):
    def show(self):
        print("Student Name:", self.name)

s = Student("Sadh")
s.show()