# Question 9: Write a lambda function using reduce() which accepts a list of numbers and returns the product of all elements.
# acc is the product so far, multiplied by each next number.

import functools

product = lambda acc, curr: acc * curr

def main():
    size = int(input('Enter number of elements : '))
    arr = []

    for i in range(size):
        no = int(input('Enter number : '))
        arr.append(no)

    res = functools.reduce(product, arr)
    print('product of element is : ', res)
    

if(__name__ == '__main__'):
    main()
