# What it does: Sum of cubes from 1 to the number.
#
# Output:
#   225

def sumCube(no): 
    sum = 0
    for i in range(1,no+1):
        sum = sum + (i ** 3)
    return sum

print(sumCube(5))