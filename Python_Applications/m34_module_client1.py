# import the whole module: call its functions as module_name.function()
import m33_arithmatic

def main():
    value1 = int(input('Enter 1st number:'))
    value2 = int(input('Enter 2st number:'))

    ans = m33_arithmatic.Addition(value1, value2)
    print('Addition is: ', ans)

    ans = m33_arithmatic.Subtraction(value1, value2)
    print('Subtraction is: ', ans)

# run main() only when this file is executed directly (not when it is imported)
if(__name__) == "__main__":
    main()