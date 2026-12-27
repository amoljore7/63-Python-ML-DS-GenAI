# What it does: Same function with a big number, so the CPU stays busy for some time.
#
# Output:
#   1562500062500000625000000000000

def sumCube(no): 
    sum = 0
    for i in range(1,no+1):
        sum = sum + (i ** 3)
    return sum

print(sumCube(50000000))