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
print('macOS version : ', platform.mac_ver()[0]) # 15.7.7 (Darwin is the core of macOS, its kernel is XNU; Sequoia is the name of macOS 15; empty on Windows/Linux)
print('Overall platform info : ', platform.platform()) # macOS-15.7.7-arm64-arm-64bit
print('Kernel version : ', platform.release()) # 24.6.0 (same as: uname -r)
print('Kernel details : ', platform.version()) # Darwin Kernel Version 24.6.0 ... xnu-11417... ARM64

print('Physical cores : ',psutil.cpu_count(logical= False)) # 12
print('Logical cores : ',psutil.cpu_count(logical= True)) # 12

RAM = psutil.virtual_memory()
print('Total RAM is : ', RAM.total / (1024 ** 3), 'GB') # 18.0 GB

HDD = psutil.disk_usage('/')
print('Total HDD is : ', HDD.total / (1024 ** 3), 'GB') # 460.4317207336426 GB
print('Used HDD size : ', HDD.used / (1024 ** 3), 'GB') # 18.897823333740234 GB
print('Free HDD size : ', HDD.free / (1024 ** 3), 'GB') # 279.94831466674805 GB

# The kernel is the core of the operating system. It manages processes, memory and devices. Linux is monolithic, while Windows and
# macOS are usually described as hybrid.

# Interview notes: kernel
# Kernel = core of the operating system; it manages processes, threads, memory and devices.
#   macOS   : XNU (part of Darwin)   hybrid       platform.system() -> Darwin
#   Windows : Windows NT kernel      hybrid       platform.system() -> Windows
#   Linux   : Linux kernel           monolithic   platform.system() -> Linux
# Monolithic = drivers and file system run inside the kernel (fast, a bad driver can crash all).
# Microkernel = only the basics run in the kernel (safer, more communication), e.g. QNX, MINIX.
# Hybrid = mix of both.
# platform.release() = kernel version on macOS/Linux (on Windows: 10, 11). platform.mac_ver()[0] = macOS version.
# Terminal (Mac/Linux): uname -sr  ->  Darwin 24.6.0
