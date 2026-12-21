# Question 4: Write a function that accepts a number n and prints all even numbers from 1 to n.

def printEven(no):
    for i in range(1,no+1):
        if i % 2 == 0:
            print(i)

no = int(input('Enter a number : '))
printEven(no)