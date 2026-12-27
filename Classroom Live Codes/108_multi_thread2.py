# What it does: Two threads are created but start() is not called, so add() and sub() never run.
#
# Output:
#   Main Thread started ...
#   Main Thread terminated ...

# parallel processing
import threading

def add(a,b):
    ans = a + b
    print('Addition is : ', ans)

def sub(a,b):
    ans = a - b
    print('Subtraction is : ', ans)

def main():
    print('Main Thread started ...')
    t1 = threading.Thread(target=add, args=(11,10))
    t2 = threading.Thread(target=sub, args=(11,10))

    print('Main Thread terminated ...')


if __name__ == '__main__':
    main()