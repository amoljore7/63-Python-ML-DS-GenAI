# What it does: Also counts CPU cores with psutil (install first: pip install psutil).
# Physical = real cores. Logical = what the OS sees, which can be more than physical.
#
# Output:
#   Processor and Architecture, then
#   Physical cores :  <number>
#   Logical cores :  <number>

# platform independent

import platform
import psutil

print('Processor : ', platform.processor())
print('Architecture : ', platform.machine())

print('Physical cores : ',psutil.cpu_count(logical= False))
print('Logical cores : ',psutil.cpu_count(logical= True))
