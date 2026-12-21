# Question 2: Write a program which contains one function chkGreater() that accepts two numbers and prints the greater number.
# Input: 10 20
# Output: 20 is greater

def chkGreater():
    a =int(input('Enter 1st Number :'))
    b =int(input('Enter 2nd Number'))

    if(a > b):
        print(a, 'is greater number')
    elif(b > a):
        print(f'{b} is greater number')
    else:
        print(f'{a} and {b} are equal')


chkGreater() 