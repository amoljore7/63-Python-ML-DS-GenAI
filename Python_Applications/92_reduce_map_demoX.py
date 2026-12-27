from functools import reduce

addition = lambda a,b: a + b

increment = lambda no: no + 1

checkEven = lambda no: no % 2 ==0

def main():
    data = [1,2,3,4,5,6]
    print('input data :', data)

    fData = list(filter(checkEven, data))
    print('data after filter :', fData)

    mData = list(map(increment, fData))
    print('data after map :', mData)

    rData = int(reduce(addition, mData))
    print('data after reduce :', rData)

if __name__ == '__main__':
    main()