import maths
import json

name = 'Shiva'

age = 26
height = 5.6
complex = 1 + 7j

list = [1, 2, 3, 4, 'Hi']
tuple = (9, 4, 1)
my_range = range(1, 10)

dict = { name: 'Shiv', age: 26 }

set = {1,2,3,4,5} # contains unique values
frozen_set = frozenset([1,2,3,4,5,6,7,8,9,10]) # immutable set (freezed totally)

is_verified = True

b = b"hello"
print(b)        # b'hello'
print(b[0])     # 104 (ASCII of 'h')

ba = bytearray(b"hello")
ba[0] = 72   # change 'h' → 'H'
print(ba)    # bytearray(b'Hello')

data = bytearray(b"hello")
mv = memoryview(data)
mv[0] = 72
print(data)   # bytearray(b'Hello')

x = None # None Type data -> Like Null

# maths.add_nums_to(5, 5)

dta = {"name":"Shiva", "age": 26, "city": "Kalaburagi"}
json_dta = json.dumps(dta)

# print(type(json_dta))

# import json

data = {"name": "Ram", "age": 25}

with open("data.json", "w") as f:
    json.dump(data, f)