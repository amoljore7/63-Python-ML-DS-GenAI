def main():
    data = []
    size = int(input('Enter the number of element :'))

    print('please enter the elements: ')

    for i in range(size):
        no = int(input())
        data.append(no)

    sum = 0
    for i in data:
        sum = sum + i

    print('Addition is :', sum)


if __name__ == '__main__':
    main()