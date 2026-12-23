# Question 3: Write a program which accepts one number and checks whether it is perfect number or not.
# Input: 6
# Output: Perfect Number

def checkPerfect(no):
    total = 0

    for i in range(1, no):
        if(no % i == 0):
            total = total + i

    if(no > 0 and total == no):
        print('Perfect Number')
    else:
        print('Not Perfect Number')

def main():
    no = int(input('Enter a number : '))
    checkPerfect(no)

if(__name__ == '__main__'):
    main()
