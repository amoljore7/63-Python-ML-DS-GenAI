# What it does: Our own filter function (filterX): it keeps the items for which the task returns True.
#
# Output:
#   Inout data :  [1, 2, 3, 4, 5, 6]
#   Filter data is :  [2, 4, 6]

def checkEven(no):
    return no % 2 == 0

def filterX(task, elements):
    result = []

    for no in elements:
        flag = task(no)
        if flag == True:
            result.append(no)
    return result

def main():
    data = [1,2,3,4,5,6]

    print('Inout data : ', data)

    fData = list(filterX(checkEven, data))
    print('Filter data is : ', fData)


if __name__ == '__main__':
    main()