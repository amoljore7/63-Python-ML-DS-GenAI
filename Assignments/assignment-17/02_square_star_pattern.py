# Question 2: Accept one number and display a square pattern of stars.
# Input : 5   Output : 5 rows of 5 stars

def main():
    no = int(input('Enter a Number : '))
    for i in range(no):
        for j in range(no):
            print('*', end=' ')
        print()  # Indented under 'for i' to start a new line after each row

    # for i in range(no):
    #     print('*' * no)

if(__name__ == '__main__'):
    main()
