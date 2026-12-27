# Question 6: Write a lambda function which accepts one number and returns True if number is odd otherwise False.

isOdd = lambda no: no % 2 != 0

def main():
    no = int(input('Enter a number : '))
    res = isOdd(no)
    print('Is odd : ', res)

if(__name__ == '__main__'):
    main()
