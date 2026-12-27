def checkEven(no):
    return no % 2 ==0

def main():
    data = [1,2,3,4,5,6]
    print('input data :', data)

    fData = list(filter(checkEven, data))
    print('data after filter :', fData)

if __name__ == '__main__':
    main()