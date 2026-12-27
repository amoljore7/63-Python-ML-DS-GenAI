# What it does: Own filterX, mapX and reduceX: even numbers, add 1, then add them all.
# reduceX starts from 0, which suits addition but not multiplication.
#
# Output:
#   Filter data is :  [2, 4, 6, 8]
#   Map data is :  [3, 5, 7, 9]
#   After Reduce data is :  24

def checkEven(no):
    return no % 2 == 0

def increament(no) :
    return no + 1

def addition(a, b) :
    return a + b

def filterX(task, elements):
    result = []

    for no in elements:
        flag = task(no)

        if flag == True:
            result.append(no)

    return result

def mapX(task,elements):
    result = []
    for no in elements:
        ret = task(no)
        result.append(ret)

    return result

# [3,5,7,9]
def reduceX(task,elements):
    ret = 0
    for no in elements:
        ret = task(ret, no)
        
    return ret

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