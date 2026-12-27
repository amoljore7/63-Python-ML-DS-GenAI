# Question 1: Write a program which accepts one number and prints multiplication table of that number.
# Input: 4
# Output: 4 8 12 16 20 24 28 32 36 40

def table(no):
    for i in range(1, 11, 1):
        print( no * i)

no = int(input('Enter a number : '))
table(no)
