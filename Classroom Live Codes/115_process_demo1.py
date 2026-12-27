# What it does: getpid() = ID of this process. getppid() = ID of its parent (the terminal).
#
# Output:
#   PID is :  25526
#   Parents PID is :  25467   (numbers change on every run)

import os

print('PID is : ', os.getpid())
print('Parents PID is : ', os.getppid())


# ps, ps -a ,  we love what we do,



