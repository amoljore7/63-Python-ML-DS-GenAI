# Question 5: Write a program which accepts one number and checks whether it is palindrome or not.
# Input: 121
# Output: Palindrome

def palindrome(no):
    original = no
    res = ''

    while(no > 0):
        digit =  no % 10
        res = res + str(digit) # we can do this too  res = (res * 10) + digit
        no = no // 10

    return int(res) == original


def main():
    no = int(input('Enter a number : '))
    result = palindrome(no)
    if(result):
        print('Number is Palindrome')
    else:
        print('Number is not Palindrome')

if(__name__ == '__main__'):
    main()