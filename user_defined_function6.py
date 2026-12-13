def Addition(no1, no2):
    result = 0
    result = no1 + no2
    return result

def main():
    value1 = int(input('Enter 1st number:'))
    value2 = int(input('Enter 2st number:'))

    sum = Addition(value1, value2)

    print('Addition is: ', sum)

if(__name__) == "__main__":
    main()