# What it does: With Pool the four PIDs are DIFFERENT: each task went to another worker process.
# The OS decides which core runs each process. The longest task decides the total time.
#
# Output:
#   PID of Main process is :  4358
#   PID is :  4387
#   PID is :  4388
#   PID is :  4389
#   PID is :  4392
#   Time required 2.61

import time
import multiprocessing
import os

def sumCube(no): 
    sum = 0
    print('PID is : ', os.getpid())
    for i in range(1,no+1):
        sum = sum + (i ** 3)
    return sum

def main():
    print('PID of Main process is : ', os.getpid())

    start_time = time.perf_counter()
    data = [10000000,20000000,30000000,40000000]
    result = []

    pObj = multiprocessing.Pool()
    result = pObj.map(sumCube, data)

    pObj.close()
    pObj.join()

    print('Result is : ', result)

    end_time = time.perf_counter()
    print(f'Time required {end_time - start_time:.4f}')


if __name__ == '__main__':
    main()