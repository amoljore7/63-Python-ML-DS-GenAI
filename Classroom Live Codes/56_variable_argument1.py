def display(*args): #variable no of arguments
    print(args)
    print(type(args)) #<class 'tuple'>
    print(len(args))

def main():
    display(10,20,30,40,50)


if __name__ == '__main__':
    main()