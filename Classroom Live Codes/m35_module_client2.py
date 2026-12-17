# import with alias: AR is a shorter name for the module m33_arithmatic
import m33_arithmatic as AR

def main():
    value1 = int(input('Enter 1st number:'))
    value2 = int(input('Enter 2st number:'))

    ans = AR.Addition(value1, value2)
    print('Addition is: ', ans)

    ans = AR.Subtraction(value1, value2)
    print('Subtraction is: ', ans)

# run main() only when this file is executed directly (not when it is imported)
if(__name__) == "__main__":
    main()