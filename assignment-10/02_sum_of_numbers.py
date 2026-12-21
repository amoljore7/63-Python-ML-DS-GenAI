# Question 2: Write a function that accepts a number n and prints the sum of the numbers from 1 to n.

def sumOfNum(n):
    sum = 0
    for i in range(n+1):
        sum = sum + i

    print(sum)


no = int(input('Enter a Number : '))
sumOfNum(no)