# Question 1: Create a module Arithmetic with functions for addition, subtraction, multiplication and division, and call them from another program with numbers taken from the user.

from mArithmatic import addition, subtraction, multiplication, division

def main():
    no1 = int(input('Enter a 1st Number : '))
    no2 = int(input('Enter a 2nd Number : '))

    print('Addition is : ', addition(no1, no2))
    print('Subtraction is : ', subtraction(no1, no2))
    print('Multiplication is : ', multiplication(no1, no2))
    print('Division is : ', division(no1, no2))

if(__name__ == '__main__'):
    main()
