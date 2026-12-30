# Question 7: Write a function which returns True if the number is divisible by 5, otherwise False.
# Input : 8    Output : False
# Input : 25   Output : True

def isDivideBy(no):
    return no % 5 == 0

def main():
    no = int(input('Accept a number : '))
    ret = isDivideBy(no)
    print(ret)

if(__name__ == '__main__'):
    main()
