# Question 4: Write a program which accepts one number and prints binary equivalent.

def binary(no):
    res = ''

    while(no > 0):
        res = str(no % 2) + res
        no = no // 2

    if(res == ''):
        res = '0'

    print('Binary is :', res)

def main():
    no = int(input('Enter a number : '))
    binary(no)

if(__name__ == '__main__'):
    main()
