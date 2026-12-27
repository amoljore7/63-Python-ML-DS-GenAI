# Question 3: Write a program which accepts one number and prints square of that number.
# Input: 5
# Output: 25

def square(n):
    return n*n


no = int(input('Enter a number :'))
ans = square(no)
print(f'Square of {no} is :', ans)