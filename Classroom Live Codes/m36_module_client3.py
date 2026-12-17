# import specific functions: call them directly, without the module name
from m33_arithmatic import Addition, Subtraction

def main():
    value1 = int(input('Enter 1st number:'))
    value2 = int(input('Enter 2st number:'))

    ans = Addition(value1, value2)
    print('Addition is: ', ans)

    ans = Subtraction(value1, value2)
    print('Subtraction is: ', ans)

# run main() only when this file is executed directly (not when it is imported)
if(__name__) == "__main__":
    main()