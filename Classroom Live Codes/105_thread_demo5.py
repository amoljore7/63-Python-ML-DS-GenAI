# What it does: No threads here: two heavy sums run one after another in the main thread.
# It takes some seconds.
#
# Output:
#   Sum of Even element :  202499999550000000
#   Sum of Odd element :  202500000000000000

def sumEven(no):
    sum = 0
    for i in range(2, no, 2):
        sum = sum + i
    print('Sum of Even element : ', sum)

def sumOdd(no):
    sum = 0
    for i in range(1, no, 2):
        sum = sum + i
    print('Sum of Odd element : ', sum)
    

def main():

    sumEven(900000000)
    sumOdd(900000000)
   

if __name__ == '__main__':
    main()