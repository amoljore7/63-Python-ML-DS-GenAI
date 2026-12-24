# Question 9: Write a lambda function which accepts two numbers and returns multiplication.

multiplication = lambda no1, no2: no1 * no2

def main():
    no1 = int(input('Enter 1st number : '))
    no2 = int(input('Enter 2nd number : '))
    res = multiplication(no1, no2)
    print('Multiplication is : ', res)

if(__name__ == '__main__'):
    main()
