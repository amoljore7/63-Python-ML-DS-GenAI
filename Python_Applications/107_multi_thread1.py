# What it does: Serial processing: only the main thread. add() runs first, then sub().
#
# Output:
#   Main Thread started ...
#   Addition is :  21
#   Subtraction is :  1
#   Main Thread terminated ...

# serial processing

def add(a,b):
    ans = a + b
    print('Addition is : ', ans)


def sub(a,b):
    ans = a - b
    print('Subtraction is : ', ans)


def main():
    print('Main Thread started ...')

    add(11,10)
    sub(11,10)

    print('Main Thread terminated ...')


if __name__ == '__main__':
    main()