# Question 3: Write a function Add() which accepts two numbers and returns their addition.
# Input : 11 5   Output : 16

def add(no1, no2):
    return no1 + no2

def main():
    no1 = int(input('Enter 1st number : '))
    no2 = int(input('Enter 2nd number : '))

    ret = add(no1, no2)
    print('Addition is : ', ret)


if(__name__ == '__main__'):
    main()
