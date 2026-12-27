import sys

def main():
    ans = 0
    no1 = int(sys.argv[1])

    no2 = int(sys.argv[2])

    ans = no1 / no2
    
    print('Division is : ', ans)

if __name__ == "__main__":
    main()