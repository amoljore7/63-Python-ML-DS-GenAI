# Question 6: Display the data type, memory address and size in bytes of a value entered by the user.

from sys import getsizeof

x = input("Enter value: ")
print("Data type :", type(x))
print("Address   :", id(x))
print("Size      :", getsizeof(x), "bytes")
