# Question 7: Accept one number and display the numbers 1 to N in every row, N times.
# Input : 5   Output : 1 2 3 4 5 (5 times)

def main():
    no = int(input('Enter a Number : '))
    for i in range(no):
        for j in range(1,no+1):
            print(j, end=' ')
        print()  # Indented under 'for i' to start a new line after each row

if(__name__ == '__main__'):
    main()
