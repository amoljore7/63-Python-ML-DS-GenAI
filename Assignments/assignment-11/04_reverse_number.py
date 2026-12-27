# Question 4: Write a program which accepts one number and prints reverse of that number.
# Input: 123
# Output: 321

def reverse(no):
    res = ''

    while(no > 0):
        digit =  no % 10
        res = res + str(digit) # we can do this too  res = (res * 10) + digit
        no = no // 10

    return int(res)


def main():
    no = int(input('Enter a number : '))
    result = reverse(no)
    print('Reverse is :', result)

if(__name__ == '__main__'):
    main()