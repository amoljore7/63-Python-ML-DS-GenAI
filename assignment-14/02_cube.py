# Question 2: Write a lambda function which accepts one number and returns cube of that number.

cube = lambda no: no * no * no

def main():
    no = int(input('Enter a number : '))
    res = cube(no)
    print('Cube is : ', res)

if(__name__ == '__main__'):
    main()
