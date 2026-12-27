def display(*args): #variable no of arguments
    print(args)
    print(type(args)) #<class 'tuple'> and tuple is heterogenous, in fact python everything is heterogenous
    print(len(args))

def main():
    display(11,90.78,'Pune', True)


if __name__ == '__main__':
    main()