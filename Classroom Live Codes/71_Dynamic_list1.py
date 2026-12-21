def main():
    data = []
    size = int(input('Enter the number of element :'))

    print('please enter the elements: ')

    for i in range(size):
        no = int(input())
        data.append(no)

    print('User entered data ', data)

if __name__ == '__main__':
    main()