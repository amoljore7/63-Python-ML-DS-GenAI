# What it does: Prints the PID inside the function. All four PIDs are the SAME:
# one process does the four tasks one by one.
#
# Output:
#   PID is :  4070
#   PID is :  4070
#   PID is :  4070
#   PID is :  4070
#   Time required 4.74

import time
import os

def sumCube(no): 
    sum = 0
    print('PID is : ', os.getpid())
    for i in range(1,no+1):
        sum = sum + (i ** 3)
    return sum

def main():
    start_time = time.perf_counter()
    data = [10000000,20000000,30000000,40000000]

    result = []

    for no in data:
       ret =  sumCube(no)
       result.append(ret)
    
    print('Result is : ', result)

    end_time = time.perf_counter()
    print(f'Time required {end_time - start_time:.4f}')


if __name__ == '__main__':
    main()