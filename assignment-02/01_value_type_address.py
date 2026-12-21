# Question 1: Display the value, type, memory address and size of a variable using built-in functions.

from sys import getsizeof

x = 10
print("Value   :", x)
print("Type    :", type(x))
print("Address :", id(x))
print("Size    :", getsizeof(x), "bytes")
