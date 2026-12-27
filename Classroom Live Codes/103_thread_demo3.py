# What it does: demo() runs in a new thread, so its ID is different from main.
#
# Output:
#   Inside main :  8568283840
#   Inside Demo :  6150418432

import threading


def demo():
    print('Inside Demo : ', threading.get_ident())

def main():
    print('Inside main : ', threading.get_ident())
    t1 = threading.Thread(target = demo)
    t1.start()

if __name__ == '__main__':
    main()