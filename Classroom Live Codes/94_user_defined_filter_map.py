def checkEven(no):
    return no % 2 == 0

def increament(no) :
    return no + 1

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

def main():
    data = [1,2,3,4,5,6]

    print('Inout data : ', data)

    fData = list(filterX(checkEven, data))
    print('Filter data is : ', fData)

    mData = list(mapX(increament, fData))
    print('Map data is : ', mData)


if __name__ == '__main__':
    main()