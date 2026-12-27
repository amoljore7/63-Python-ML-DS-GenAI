# Question 10: Write a lambda function using filter() which accepts a list of numbers and returns the count of even numbers.
# filter() gives the even numbers and len() counts them.

countOfEvenNum = lambda num: num % 2 == 0

def main():
    size = int(input('Enter number of elements : '))
    arr = []

    for i in range(size):
        no = int(input('Enter number : '))
        arr.append(no)

    res = list(filter(countOfEvenNum, arr))
    print('Count Of Even Num is : ', len(res))
    

if(__name__ == '__main__'):
    main()
