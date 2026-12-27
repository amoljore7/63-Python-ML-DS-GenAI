# Question 2: Write a program which accepts radius of circle and prints area of circle.

import math

def calculateArea(radius):
    area = math.pi * radius ** 2
    print('Area of circle :', round(area, 2))

def main():
    radius = float(input('Enter radius : '))
    calculateArea(radius)

if(__name__ == '__main__'):
    main()
