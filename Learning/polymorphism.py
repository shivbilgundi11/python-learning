class Animal:
    def __init__(self, type, age):
        self.type = type
        self.age = age

    def getType(self):
        return self.type
    
    def getAge(self):
        return self.age

    
class Dog(Animal):
    def __init__(self, type, age, breed):
        super().__init__(type, age)
        self.breed = breed


class Cat(Animal):
    def __init__(self, type, age, breed):
        super().__init__(type, age)
        self.breed = breed

dog1 = Dog('Dog', 6, 'lab')
cat1 = Cat('Cat', 4, 'tiger')


for x in (dog1, cat1):
    print(x.getType(), x.getAge())
