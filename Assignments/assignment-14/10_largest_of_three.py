# Question 10: Write a lambda function which accepts three numbers and returns largest number.

largest = lambda no1, no2, no3: no1 if no1 >= no2 and no1 >= no3 else (no2 if no2 >= no3 else no3)

def main():
    no1 = int(input('Enter 1st number : '))
    no2 = int(input('Enter 2nd number : '))
    no3 = int(input('Enter 3rd number : '))
    res = largest(no1, no2, no3)
    print('Largest is : ', res)

if(__name__ == '__main__'):
    main()
