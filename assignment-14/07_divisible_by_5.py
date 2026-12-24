# Question 7: Write a lambda function which accepts one number and returns True if divisible by 5.

isDivisible = lambda no: no % 5 == 0

def main():
    no = int(input('Enter a number : '))
    res = isDivisible(no)
    print('Is divisible by 5 : ', res)

if(__name__ == '__main__'):
    main()
