# Question 4: Accept one number and return the addition of its factors.
# Input : 12   Output : 16   (1+2+3+4+6)

def factor(no):
    add = 0
    for i in range(1, no):
        if(no % i == 0):
            add = add + i
    print(add)

def main():
    no = int(input('Enter a one number : '))
    factor(no)

if(__name__ == '__main__'):
    main()
