# Question 8: Write a lambda function using filter() which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5.
# Both conditions must be true, so they are joined with and.

import functools

def main():
    size = int(input('Enter number of list string : '))
    data = list()

    for i in range(size):
        no = int(input())
        data.append(no)

    res = list(filter(lambda no: no % 3 == 0 and no % 5 ==0 ,data ))
    print('List of number divisible 3 & 5 : ', res)

if(__name__ == '__main__'):
    main()
