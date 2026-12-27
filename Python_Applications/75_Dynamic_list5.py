def summation(values):
    sum = 0
    
    for i in values:
        sum = sum + i

    return sum

def main():
    data = []
    size = int(input('Enter the number of element :'))

    print('please enter the elements: ')

    for i in range(size):
        no = int(input())
        data.append(no)

    sum = summation(data)

    print('Summation is :', sum)
  
if __name__ == '__main__':
    main()