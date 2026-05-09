# def changecase(funct):
#     def myinner():
#         return funct().upper()
#     return myinner

# @changecase
# def myfunction():
#     return "Hello World"

# # print(myfunction())

# def changecase(funct):
#     def inner_funct(name):
#         return funct(name).upper()
#     return inner_funct

# @changecase
# def my_function(name):
#     return f'Hello {name}'

# print(my_function('Shiv'))

# def change_case(n):
#     def changecase(funct):
#         def inner_funct():
#             if n == 1:
#                 a = funct().upper()
#             else:
#                 a = funct().lower()
#             return a
#         return inner_funct
#     return changecase

# @change_case(1)
# def my_function():
#     return 'Hello Shiva'

# print(my_function())

def changecase(func):
  def myinner():
    return func().upper()
  return myinner

def addgreeting(func):
  def myinner():
    return "Hello " + func() + " Have a good day!"
  return myinner

@changecase
@addgreeting
def myfunction():
  return "Tobias"

# print(myfunction())

x = lambda a, b: a + b + 10

# print(x(2, 3))

nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

new_nums = list(filter(lambda x: x > 5, nums))

# print(new_nums)

def countdown(n):
  if n <= 0:
    print('Done!')
  else:
    print(n)
    countdown(n - 1)

# countdown(10)

def fibonacci(n):
  if n <= 1:
    return n
  else:
    return fibonacci(n - 1) + fibonacci(n - 2)

# print(fibonacci(7))

def count_up_to(n):
  i = 1
  while i <= n:
    yield i
    i += 1

gen = count_up_to(10)

# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))

def echo_generator():
  while True:
    received = yield
    print("Received:", received)

gen = echo_generator()
next(gen) # Prime the generator
gen.send("Hello")
gen.send("World")

rng = range(10)

# print(rng)

print(len("Hello\n"))
