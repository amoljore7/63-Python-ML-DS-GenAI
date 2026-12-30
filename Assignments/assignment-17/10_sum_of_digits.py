# Question 10: Accept a number and return the addition of its digits.
# Input : 5187934   Output : 37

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
