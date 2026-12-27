# Question 3: Write a program which accepts one number and prints sum of digits.
# Input: 123
# Output: 6

def sum(no):
    ans = 0

    while(no > 0):
        digit =  no % 10
        ans = ans + digit
        no = no // 10

    return ans


def main():
    no = int(input('Enter a number : '))
    result = sum(no)
    print('Sum is :', result)

if(__name__ == '__main__'):
    main()