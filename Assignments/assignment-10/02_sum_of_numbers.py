# Question 2: Write a program which accepts one number and prints sum of first N natural numbers.
# Input: 5
# Output: 15

def sumOfNum(n):
    sum = 0
    for i in range(n+1):
        sum = sum + i

    print(sum)


no = int(input('Enter a Number : '))
sumOfNum(no)