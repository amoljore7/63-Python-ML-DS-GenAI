# What it does: Two new threads, so main, demo and hello all have different IDs.
#
# Output:
#   Inside main :  <id 1>
#   Inside Demo :  <id 2>
#   Inside Hello :  <id 3>

import threading


def demo():
    print('Inside Demo : ',threading.get_ident())

def hello():
    print('Inside Hello : ',threading.get_ident())

def main():
    print('Inside main : ', threading.get_ident())
    t1 = threading.Thread(target = demo)
    t2 = threading.Thread(target = hello)

    t1.start()
    t2.start()

if __name__ == '__main__':
    main()