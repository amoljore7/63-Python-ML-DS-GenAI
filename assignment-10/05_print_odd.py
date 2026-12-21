# Question 5: Write a function that accepts a number n and prints all odd numbers from 1 to n.

def printOddNumber(no):
    for i in range(1,no+1):
        if i % 2 != 0:
            print(i)

no = int(input('Enter a number : '))
printOddNumber(no)