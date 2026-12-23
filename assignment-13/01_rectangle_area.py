# Question 1: Write a program which accepts length and width of rectangle and prints area.

def calculateArea(length, width):
    area = length * width
    print('Area of rectangle :', area)

def main():
    length = float(input('Enter length : '))
    width = float(input('Enter width : '))
    calculateArea(length, width)

if(__name__ == '__main__'):
    main()
