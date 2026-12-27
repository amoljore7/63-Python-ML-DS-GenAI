# What it does: A normal function call stays in the same process, so both PIDs are the same.
#
# Output:
#   PID is :  25528
#   PID is :  25528

import os

def demo():
    print('PID is : ', os.getpid())

print('PID is : ', os.getpid())

demo()



