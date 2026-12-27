# What it does: With two or more values, a last comma makes no difference: both are tuples.
#
# Output:
#   tuple, tuple

a = (11, 10)
b = (11, 10,)

print(type(a)) # tuple
print(type(b)) # tuple


