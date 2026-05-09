# functions

def greet(msg):
    print(msg)


# greet(msg = 'Hello Bro!')


def add(a = 0, b = 0, *nums):
    print(nums)
    print(a + b)


# add(a = 5, b = 5)
# add(1,2,3,4,5,6,7,8)


def log_call(func):
    def inner():
        print('Function started')
        func()
        print('Function started')
    return inner

@log_call
def my_function():
    print('Hello Shiv')

# my_function()

import time

def repeat_twice(repeatations):
    def wrapper(funct):
        def inner(name):
            for _ in range(0, repeatations):
                funct(name)
        return inner
    return wrapper


def debounce(func):
    def inner(name):
        print('Starting...')
        time.sleep(2)
        func(name)
        time.sleep(3)
        print('Got the user')
        print('Finished!')
    return inner


# @debounce

@repeat_twice(2)
def search(name):
    print(f'Searching for user: {name} in the db.')


# search('John')

nums = [1, 2, 3, 4, 5]

print(list(map(lambda z: z * 2, nums)))
