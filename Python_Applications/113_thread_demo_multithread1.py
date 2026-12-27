# What it does: Two threads without join(): main stops the timer before the threads finish,
# so the time shown is not the real work time.
#
# Output:
#   Sum Even thread started
#   Sum Odd thread started
#   Times required : 0.0190
#   Main Thread Terminated ...
#   (sums are printed after this)

# parallel processing

import time
import threading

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

    t1 = threading.Thread(target=sumEven, args=(900000,))
    t2 = threading.Thread(target=sumOdd, args=(900000,))

    t1.start()
    t2.start()

    endTime = time.perf_counter()

    print(f'Times required : {endTime - startTime:.4f} ') # Times required : 14.7399  sec

    print('Main Thread Terminated ... ')

if __name__ == '__main__':
    main()