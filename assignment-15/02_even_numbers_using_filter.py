# Question 2: Write a lambda function using filter() which accepts a list of numbers and returns a list of even numbers.
# filter() keeps only the numbers for which the lambda returns True.

isEven = lambda x : x % 2 == 0

def main():
    # arr = list()
    size = int(input('Enter the number of element : '))

    arr = [0] * size #Creates a list of 'size' zeros: [0, 0, 0, ...]

    for i in range(size):
        print("i is ", i)
        no = int(input())
        # arr.append(no)
        arr[i] = no

    ans = list(filter(isEven,arr))
    print('data after filter :', ans)

if(__name__ == '__main__'):
    main()
