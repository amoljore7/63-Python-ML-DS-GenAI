def main():
    ans = 0
    try:
        print('Enter 1st number : ')
        no1 = int(input())

        print('Enter 2st number : ')
        no2 = int(input())

        ans = no1 / no2
    except ZeroDivisionError:
        print('Unable to divide by zero')
    except ValueError:
        print('Unable to divide with non integer value')
    else:
        print('Division is : ', ans)
    finally:
        print('Inside Finally block')


if __name__ == "__main__":
    main()