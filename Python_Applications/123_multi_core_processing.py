# What it does: The same four tasks with multiprocessing.Pool. The Pool shares them between
# worker processes, which run at the same time on different cores.
#
# Output:
#   Result is : [four sums]
#   Time required 3.01

import time
import multiprocessing

def sumCube(no): 
    sum = 0
    for i in range(1,no+1):
        sum = sum + (i ** 3)
    return sum

def main():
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