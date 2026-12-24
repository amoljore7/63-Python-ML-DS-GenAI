# Question 4: Write a lambda function which accepts two numbers and returns minimum number.

minimum = lambda no1, no2: no1 if no1 < no2 else no2

def main():
    no1 = int(input('Enter 1st number : '))
    no2 = int(input('Enter 2nd number : '))
    res = minimum(no1, no2)
    print('Minimum is : ', res)

if(__name__ == '__main__'):
    main()
