# Question 6: Accept a number and check whether it is positive, negative or zero.
# Input : 11   Output : Positive Number
# Input : -8   Output : Negative Number
# Input : 0    Output : Zero

def main():
    no = int(input('Accept a number : '))
    if(no == 0):
        print('Number is Zero')
    elif(no > 0):
        print('Number is Positive')
    else:
        print('Number is Negative')

if(__name__ == '__main__'):
    main()
