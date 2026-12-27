# Question 4: Write a lambda function using reduce() which accepts a list of numbers and returns the addition of all elements.
# reduce() combines two values at a time until one value is left.

import functools

addition = lambda a,b : a + b

def main():
    size = int(input('Enter number of elements : '))
    arr = []

    for i in range(size):
        no = int(input(f'Enter {i} : number : '))
        arr.append(no)

    print('data  : ', arr)
    res = functools.reduce(addition, arr)
    print('data after reduce : ', res)

if __name__ == '__main__':
    main()
