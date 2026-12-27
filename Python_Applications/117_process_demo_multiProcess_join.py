# What it does: Same work as 114, but with two processes. Each has its own memory and GIL,
# so they can run at the same time on different cores.
#
# Output:
#   both sums (order can change), then
#   Times required : 1.41

# parallel processing

import multiprocessing
import time

def sumEven(no):
    sum = 0
    print('Sum Even thread started')
    for i in range(2, no, 2):
        sum = sum + i
    print('Sum of Even element : ', sum)

def sumOdd(no):
    sum = 0
    print('Sum Odd thread started')
    for i in range(1, no, 2):
        sum = sum + i
    print('Sum of Odd element : ', sum)
    

def main():
    print('Main Thread started ... ')

    startTime = time.perf_counter()

    t1 = multiprocessing.Process(target=sumEven, args=(90000000,))
    t2 = multiprocessing.Process(target=sumOdd, args=(90000000,))

    t1.start()
    t2.start()

    t1.join() # mall example, separate 3 car for 3 person
    t2.join()

    endTime = time.perf_counter()

    print(f'Times required : {endTime - startTime:.4f} ')

    print('Main Thread Terminated ... ')

if __name__ == '__main__':
    main()