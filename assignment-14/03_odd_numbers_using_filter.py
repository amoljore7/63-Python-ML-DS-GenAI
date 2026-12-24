# Question 3: Write a lambda function using filter() which accepts a list of numbers and returns a list of odd numbers.
# A number is odd when the remainder after dividing by 2 is not 0.

isOdd = lambda x : x % 2 != 0

def main():
    size = int(input('Enter number of elements : '))
    arr = []

    for i in range(size):
        no = int(input(f'Enter {i} : number : '))  # f-string: injects variable values inside {}
        arr.append(no)

    res = list(filter(isOdd, arr))
    print('data after filter : ', res)

if __name__ == '__main__':
    main()
