# Question 6: Accept one number and display a star triangle which becomes smaller.
# Input : 5   Output : 5 stars, then 4, 3, 2, 1

def main():
    no = int(input('Enter a Number : '))
    for i in range(no,0,-1):
        for j in range(i):
            print('*', end=' ')
        print()  # Indented under 'for i' to start a new line after each row

if(__name__ == '__main__'):
    main()
