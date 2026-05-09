class Vehical:
    def __init__(self, brand, name, price):
        self.brand = brand
        self.name = name
        self.__price = price

    def get_price(self):
        return self.__price
    
    def set_price(self, new_price):
        if new_price > self.__price:
            self.__price = new_price
        else:
            print('Price cannot be less then current price!')


bmw = Vehical('BMW', 'M4', 500000)

print(bmw.brand)
print(bmw.name)

print(bmw.get_price())

bmw.set_price(600000)
print(bmw.get_price())

# Encapsulation is nothing but the executing same method with different output in different classes using loop (for).