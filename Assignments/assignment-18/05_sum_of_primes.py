# Question 5: Accept N numbers into a list and return the addition of all prime numbers (ChkPrime() in module MarvellousNum, ListPrime() here).
# Input : 13 5 45 7 4 56 10 34 2 5 8   Output : 32

from MarvellousNum import ChkPrime

def ListPrime(data):
    ret = 0
    for no in data:
        if(ChkPrime(no)):
            ret = ret + no
    return ret


def main():
    size = int(input('Enter size of elements : '))

    data = list()

    for i in range(size):
        no = int(input())
        data.append(no)

    print('Addition of prime numbers is : ', ListPrime(data))


if(__name__ == '__main__'):
    main()
