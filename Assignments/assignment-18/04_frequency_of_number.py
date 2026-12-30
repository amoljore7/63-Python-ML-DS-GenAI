# Question 4: Accept N numbers into a list, accept one more number and return its frequency in the list.
# Input : 13 5 45 7 4 56 5 34 2 5 65, search 5   Output : 3

def main():
    size = int(input('Enter size of elements : '))

    data = list()
    for i in range(size):
        no = int(input())
        data.append(no)

    no = int(input('Enter number for frequency : '))

    count = 0

    for i in data:
        if(i == no):
            count = count + 1

    print(f'Frequency of {no} is {count} times in list.')


if(__name__ == '__main__'):
    main()
