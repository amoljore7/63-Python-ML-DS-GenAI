# Question 2: Write a program which accepts one number and prints count of digits in that number.
# Input: 7521
# Output: 4

def count(no):
    counter = 0

    while(no > 0):
        no = no // 10
        counter = counter +1
    return counter


def main():
    no = int(input('Enter a number : '))
    result = count(no)
    print('Count is :', result)

if(__name__ == '__main__'):
    main()