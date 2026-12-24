# Question 6: Write a lambda function using reduce() which accepts a list of numbers and returns the minimum element.
# acc holds the smallest number seen so far.

import functools

# Keeps 'acc' if it is smaller than 'curr', otherwise switches to 'curr'
minimum = lambda acc, curr: acc if acc < curr else curr

def main():
    size = int(input('Enter number of elements : '))
    arr = []

    for i in range(size):
        no = int(input('Enter number : '))
        arr.append(no)

    res = functools.reduce(minimum, arr)
    print('minimum element is : ', res)
    

if(__name__ == '__main__'):
    main()
