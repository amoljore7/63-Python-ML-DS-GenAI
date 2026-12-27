# What it does: start() runs both threads. There is no join(), so the order of the lines is not guaranteed.
#
# Output:
#   Main Thread started ...
#   Addition is :  21
#   Subtraction is :  1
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
    t1 = threading.Thread(target=add, args=(11,10,))
    t2 = threading.Thread(target=sub, args=(11,10,))

    t1.start()
    t2.start()

    print('Main Thread terminated ...')


if __name__ == '__main__':
    main()