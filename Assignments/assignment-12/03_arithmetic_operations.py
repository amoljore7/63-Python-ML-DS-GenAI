# Question 3: Write a program which accepts two numbers and prints addition, subtraction, multiplication and division.

def addition(no1, no2):
    return no1 + no2

def multiplication(no1,no2):
    return no1 * no2

def subtraction(no1,no2):
    return no1 - no2

def division(no1,no2):
    return no1 / no2

def main():
    no1 = int(input('Enter a 1st number : '))
    no2 = int(input('Enter a 2nd number : '))

    add = addition(no1, no2)
    mul = multiplication(no1, no2)
    sub = subtraction(no1, no2)
    div = division(no1, no2)

    print('Addition is : ', add)
    print('Multiplication is : ', mul)
    print('Subtraction is : ', sub)
    print('Division is : ', div)

if(__name__ == '__main__'):
    main()