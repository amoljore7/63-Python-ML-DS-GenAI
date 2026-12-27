# What it does: Every program has a main thread. get_ident() gives the ID of the current thread.
#
# Output:
#   Inside main :  8568283840   (number changes)

import threading

def main():
    print('Inside main : ', threading.get_ident())


if __name__ == '__main__':
    main()