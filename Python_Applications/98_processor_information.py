# What it does: The platform module tells the processor name and the machine architecture.
# arm64 is the 64 bit ARM chip of Apple Silicon Macs. Other machines show other values.
#
# Output:
#   Processor :  arm
#   Architecture :  arm64

# platform independent

import platform

print('Processor : ', platform.processor())
print('Architecture : ', platform.machine())