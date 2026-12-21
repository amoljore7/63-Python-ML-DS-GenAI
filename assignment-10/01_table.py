# Question 1: Write a function that accepts a number and prints its multiplication table (1 to 10).

def table(no):
    for i in range(1, 11, 1):
        print( no * i)

no = int(input('Enter a number : '))
table(no)
