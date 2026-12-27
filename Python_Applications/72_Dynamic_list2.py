def summation(values):
    print('Values from main function : ', values)

def main():
    data = []
    size = int(input('Enter the number of element :'))

    print('please enter the elements: ')

    for i in range(size):
        no = int(input())
        data.append(no)

    result = summation(data)
    print('Result is:', result)

if __name__ == '__main__':
    main()