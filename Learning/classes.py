class Car:
    def __init__(self, name, brand, color):
        self.name = name
        self.brand = brand
        self.color = color

    def drive(self):
        print(f"The {self.name} is being driven...")

    
bmw_m4 = Car('M4', 'BMW', 'Black')

# bmw_m4.drive()

# print()

class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

  def __str__(self):
    return f"{self.name} ({self.age})"

p1 = Person("Tobias", 36)
# print(p1)

# ======================== Inheritence ========================
class Person:
    def __init__(self, firstname, lastname):
      self.firstname  = firstname
      self.lastname = lastname

    def printname(self):
       print(f'Hi, {self.firstname} {self.lastname}')


class Student(Person):
   def __init__(self, fname, lname, year):
      super().__init__(fname, lname)
      self.graduationyear = year


student_1 = Student('John', 'Doe', 2026)

print(student_1.firstname)
print(student_1.lastname)
