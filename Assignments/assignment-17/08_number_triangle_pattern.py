# Question 8: Accept one number and display a number triangle: 1, then 1 2, up to N.
# Input : 5   Output : 1 / 1 2 / 1 2 3 / 1 2 3 4 / 1 2 3 4 5

def main():
    no = int(input('Enter a Number : '))
    for i in range(1,no+1):
        for j in range(1,i+1):
            print(j, end=' ')
        print()  # Indented under 'for i' to start a new line after each row

if(__name__ == '__main__'):
    main()
