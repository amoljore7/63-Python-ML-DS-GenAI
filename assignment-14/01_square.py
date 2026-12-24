# Question 1: Write a lambda function which accepts one number and returns square of that number.

square = lambda no: no * no

def main():
    no = int(input('Enter a number : '))
    res = square(no)
    print('Square is : ', res)

if(__name__ == '__main__'):
    main()
