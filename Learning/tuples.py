my_tuple = ('abc', True, {'hello', 'hi'}, False)

print(my_tuple)

# immutable
# But can be converted to the list and then modify as needed and later again convert to the tuple using the tuple() method.
# methods
# index() - takes value and returns its index
# print(my_tuple.index('abc'))

# count() -> takes value and returns the total count of that value in the tuple.
print(my_tuple.count('abc')) # 1