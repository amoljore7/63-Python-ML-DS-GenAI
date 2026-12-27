# What it does: join() makes main wait for both threads, so the time is correct.
# Threads take turns for heavy work (GIL), so they are not really parallel.
#
# Output:
#   both sums, then
#   Times required : 2.03   (changes on every run)

# parallel processing

import threading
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

    t1 = threading.Thread(target=sumEven, args=(90000000,))
    t2 = threading.Thread(target=sumOdd, args=(90000000,))

    t1.start()
    t2.start()

    t1.join() # mall example
    t2.join()

    endTime = time.perf_counter()

    print(f'Times required : {endTime - startTime:.4f} ') # Times required : 14.7399  sec

    print('Main Thread Terminated ... ')

if __name__ == '__main__':
    main()