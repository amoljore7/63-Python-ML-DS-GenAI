# Question 5: Write a program which accepts one number and prints all odd numbers till that number.

def printOddNumber(no):
    for i in range(1,no+1):
        if i % 2 != 0:
            print(i)

no = int(input('Enter a number : '))
printOddNumber(no)