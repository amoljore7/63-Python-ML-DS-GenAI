# Question 5: Write a lambda function using reduce() which accepts a list of numbers and returns the maximum element.
# acc holds the biggest number seen so far.

import functools

# acc = accumulator (running max), curr = current element, "Return acc if acc > curr, else return curr."
maximum = lambda acc, curr: acc if acc > curr else curr

def main():
    size = int(input('Enter number of elements : '))
    arr = []

    for i in range(size):
        no = int(input('Enter number : '))
        arr.append(no)

    res = functools.reduce(maximum, arr)
    print('Maximum element is : ', res)
    

if(__name__ == '__main__'):
    main()
