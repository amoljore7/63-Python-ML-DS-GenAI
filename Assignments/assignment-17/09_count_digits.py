# Question 9: Accept a number and return the number of digits in it.
# Input : 5187934   Output : 7

def count(no):
    counter = 0

    while(no > 0):
        no = no // 10
        counter = counter +1
    return counter

def main():
    no = int(input('Enter a Number : '))
    result = count(no)
    print('Count is :', result)

if(__name__ == '__main__'):
    main()
