# Question 1: Accept N numbers, store them in a list and return the addition of all elements.
# Input : 13 5 45 7 4 56   Output : 130

def main():
    size = int(input('Enter size of elements : '))

    data = list()

    for i in range(size):
        no = int(input())
        data.append(no)

    ret = 0
    for i in data:
        ret = ret + i

    print('Addition of list data is : ', ret)


if(__name__ == '__main__'):
    main()
