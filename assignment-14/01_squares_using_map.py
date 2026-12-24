# Question 1: Write a lambda function using map() which accepts a list of numbers and returns a list of squares of each number.
# map() runs the lambda on every number and returns the new values.

square = lambda no: no * no

def main():

    data = []
    size = int(input('Enter number of element : '))

    print('Enter elements : ')
    for i in range(1, size + 1):
        no = int(input())
        data.append(no)


    ans = list(map(square, data))
    print('data after map :', ans)


if(__name__ == '__main__'):
    main()
