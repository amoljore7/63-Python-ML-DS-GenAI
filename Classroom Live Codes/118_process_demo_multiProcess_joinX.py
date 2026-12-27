# What it does: The main process creates two child processes. Each child has its own PID,
# and its parent PID is the main process PID.
#
# Output:
#   Main Process started with PID :  25560
#   SumEven ... PID 25563, parent 25560
#   SumOdd  ... PID 25564, parent 25560

# parallel processing

import multiprocessing
import os

def sumEven():
    print('SumEven process started with PIP : ', os.getpid())
    print('PID of parent of SumEven is : ', os.getppid())


def sumOdd():
    print('SumOdd process started with PIP : ', os.getpid())
    print('PID of parent of SumOdd is : ', os.getppid())
    

def main():
    print('Main Process started with PID : ', os.getpid())
    print('PID of Parent process of Main process is : ', os.getppid())


    t1 = multiprocessing.Process(target=sumEven)
    t2 = multiprocessing.Process(target=sumOdd)

    t1.start()
    t2.start()

    t1.join() # mall example, separted 3 car for 3 person
    t2.join()

    print('Main Process Terminated ... ')

if __name__ == '__main__':
    main()