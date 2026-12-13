from sys import getsizeof

x = 10
print("Value   :", x)
print("Type    :", type(x))
print("Address :", id(x))
print("Size    :", getsizeof(x), "bytes")
