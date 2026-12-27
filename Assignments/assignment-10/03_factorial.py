# Question 3: Write a program which accepts one number and prints factorial of that number.
# Input: 5
# Output: 120

def factorial(no):
    num = no
    result = 1

    while(num > 0):
        result = result * num
        num = num -1

    print(result)

no = int(input('Enter a number : '))
factorial(no)