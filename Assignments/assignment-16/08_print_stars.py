# Question 8: Accept a number and print that many "*" on the screen.
# Input : 5   Output : * * * * *

def main():
    no = int(input('Accept a number : '))
    for i in range(no):
        print('*',end=' ')

if(__name__ == '__main__'):
    main()
