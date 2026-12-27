# What it does: A one value tuple needs the comma. This is why a thread takes args=(value,).
#
# Output:
#   int, tuple

a = (11)
b = (11,)

print(type(a)) # int
print(type(b)) # tuple


