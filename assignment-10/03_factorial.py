# Question 3: Write a function that accepts a number and prints its factorial.

def factorial(no):
    num = no
    result = 1

    while(num > 0):
        result = result * num
        num = num -1

    print(result)

no = int(input('Enter a number : '))
factorial(no)