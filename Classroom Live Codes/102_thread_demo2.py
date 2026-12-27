# What it does: A normal function call runs in the same (main) thread, so both IDs are the same.
#
# Output:
#   Inside main :  8568283840
#   Inside Demo :  8568283840

import threading


def demo():
    print('Inside Demo : ', threading.get_ident())

def main():
    print('Inside main : ', threading.get_ident())
    demo()


if __name__ == '__main__':
    main()