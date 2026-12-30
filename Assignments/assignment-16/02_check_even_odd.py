# Question 2: Write a function ChkNum() which accepts a number and says whether it is even or odd.
# Input : 11   Output : Odd Number
# Input : 8    Output : Even Number

def checkNum(no):
    if(no % 2 == 0):
        print('Even Number')
    else:
        print('Odd Number')


def main():

    no = int(input('Enter an number : '))
    checkNum(no)

if __name__ == '__main__':
    main()
