# Question 3: Accept N numbers, store them in a list and return the minimum number.
# Input : 13 5 45 7   Output : 5

def main():
    size = int(input('Enter size of elements : '))

    data = list()

    for i in range(size):
        no = int(input())
        data.append(no)

    min = data[0]
    for i in data:
        if(min > i):
            min = i

    print('Minimum no from list : ', min)


if(__name__ == '__main__'):
    main()
