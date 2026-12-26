import time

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

    startTime = time.perf_counter()

    sumEven(900000000)
    sumOdd(900000000)

    endTime = time.perf_counter()

    print(f'Times required : {endTime - startTime:.4f} ') # Times required : 14.7399  sec


   

if __name__ == '__main__':
    main()