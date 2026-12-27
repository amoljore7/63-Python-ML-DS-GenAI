# Question 5: Write a lambda function which accepts one number and returns True if number is even otherwise False.

isEven = lambda no: no % 2 == 0

def main():
    no = int(input('Enter a number : '))
    res = isEven(no)
    print('Is even : ', res)

if(__name__ == '__main__'):
    main()
