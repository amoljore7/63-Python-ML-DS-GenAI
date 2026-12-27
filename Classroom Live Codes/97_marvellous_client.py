# What it does: Same as 96, but filterX, mapX and reduceX are imported from our module m98_marvellous_tools.
#
# Output:
#   Filter data is :  [2, 4, 6, 8]
#   Map data is :  [3, 5, 7, 9]
#   After Reduce data is :  24

from m98_marvellous_tools import filterX, mapX, reduceX

checkEven= lambda no: no % 2 == 0

increament = lambda no: no + 1

addition = lambda a, b: a + b

def main():
    data = [1,2,3,4,5,6,7,8,9]

    print('Inout data : ', data)

    fData = list(filterX(checkEven, data))
    print('Filter data is : ', fData) # 2,4,6,8

    mData = list(mapX(increament, fData))
    print('Map data is : ', mData) # 3,5,7,9

    rData = reduceX(addition, mData)
    print('After Reduce data is : ', rData) # 24


if __name__ == '__main__':
    main()