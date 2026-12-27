# What it does: Processor, operating system, cores, RAM and disk details (needs psutil).
# Dividing by 1024 ** 3 converts bytes into GB.
#
# Output:
#   Processor, Architecture, Operating System, platform info,
#   cores, Total RAM in GB, total / used / free disk in GB
#   (values depend on the machine)

# platform independent

import platform
import psutil

print('Processor : ', platform.processor()) # arm
print('Architecture : ', platform.machine()) # arm64
print('Operating System : ', platform.system()) # Darwin
print('Overall platform info : ', platform.platform()) # macOS-15.7.7-arm64-arm-64bit

print('Physical cores : ',psutil.cpu_count(logical= False)) # 12
print('Logical cores : ',psutil.cpu_count(logical= True)) # 12

RAM = psutil.virtual_memory()
print('Total RAM is : ', RAM.total / (1024 ** 3), 'GB') # 18.0 GB

HDD = psutil.disk_usage('/')
print('Total HDD is : ', HDD.total / (1024 ** 3), 'GB') # 460.4317207336426 GB
print('Used HDD size : ', HDD.used / (1024 ** 3), 'GB') # 18.897823333740234 GB
print('Free HDD size : ', HDD.free / (1024 ** 3), 'GB') # 279.94831466674805 GB


