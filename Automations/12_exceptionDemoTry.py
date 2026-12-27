def main():
    ans = 0
    try:
        print('Enter 1st number : ')
        no1 = int(input())

        print('Enter 2st number : ')
        no2 = int(input())

        ans = no1 / no2
    except ZeroDivisionError:
        print('unable to divide by zero')

    print('Division is : ', ans)


if __name__ == "__main__":
    main()