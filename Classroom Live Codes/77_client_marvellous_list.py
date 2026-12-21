# from m76_marvellous_list import summation
import m76_marvellous_list

def main():
    data = []
    size = int(input('Enter the number of element :'))

    print('please enter the elements: ')

    for i in range(size):
        no = int(input())
        data.append(no)

    sum = m76_marvellous_list.summation(data)

    print('Summation is :', sum)
  
if __name__ == '__main__':
    main()