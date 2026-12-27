# What it does: Four big tasks, one after another, in a single process. Time is noted.
#
# Output:
#   Result is : [four sums]
#   Time required 5.17

import time

def sumCube(no): 
    sum = 0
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