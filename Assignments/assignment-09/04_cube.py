# Question 4: Write a program which accepts one number and prints cube of that number.

def cube(n):
    return n*n*n

no = int(input('Enter a number :'))
ans = cube(no)

print('Cube is :', ans)