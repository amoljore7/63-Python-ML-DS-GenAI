# What it does: type() of similar looking values. (11) is only an int; (11,) is a tuple because of the comma.
#
# Output:
#   int, str, int, list, tuple

a = 11
b = "11"
c = (11)
d = [11]
e = (11,)

print(type(a)) # int
print(type(b)) # str
print(type(c)) # int
print(type(d)) # list
print(type(e)) # tuple


