# Question 2: Accept N numbers, store them in a list and return the maximum number.
# Input : 13 5 45 7 4 56 34   Output : 56

def main():
    size = int(input('Enter size of elements : '))

    data = list()

    for i in range(size):
        no = int(input())
        data.append(no)

    max = data[0]
    for i in data:
        if(i > max):
            max = i

    print('Maximum no from list : ', max)


if(__name__ == '__main__'):
    main()
