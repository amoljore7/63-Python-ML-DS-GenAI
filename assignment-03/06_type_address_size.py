from sys import getsizeof

x = input("Enter value: ")
print("Data type :", type(x))
print("Address   :", id(x))
print("Size      :", getsizeof(x), "bytes")
