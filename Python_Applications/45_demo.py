# write a program to display value, type and memory address of a variable

# x =10

# print("Value of X is: ", x)
# print('Type of X is :', type(x))
# print('Memory address of X is : ', id(x))

#--------------------------------------------------------------

# What is the diff between, explain using id()
# a =10
# b = 10

# print("id of a is:", id(a))
# print("id of b is:", id(b))

# a =[10]
# b=[10]

# print("id of a is:", id(a))
# print("id of b is:", id(b))

#--------------------------------------------------------------


# print('Enter 1st number:')
# no1 = int(input())

# print('Enter 2nd number: ')
# no2 = int(input())

# add = no1 + no2
# sub = no1 - no2
# mul = no1 * no2
# div = no1 / no2

# print('Addition of is: ',add)    
# print('Subtraction of is: ',sub)    
# print('Multiplication of is: ',mul)    
# print('Division of is: ',div)    

#--------------------------------------------------------------


# print('Enter your name:')
# name = input()

# print('Enter your age:')
# age = int(input())

# print('Hello', name, ', you will turn', age + 1, 'next year')

# #--------------------------------------------------------------

# print('10' + '20') # 1020
# print(10 + 20) # 30

# #--------------------------------------------------------------


# a = {1,2,3,4,5}
# b = {1,2,3,10}

# c = a | b
# print(c)

# c = a & b
# print(c)

# c = b - a
# print(10 in b)

# #--------------------------------------------------------------

# student = {'name':'John', 'age':20, 'course':['Math', 'CompSci', 'Physics']}

# for key, value in student.items():
#     print(key, ':', value)

# menu = ['Pizza', 'Burger', 'Pasta', 'Salad']
# menu2 = ['Pizza', 'Burger', 'Pasta', 'Salad']

# c = menu
# print(menu)
# print(c)

# for index, item in enumerate(menu, start=1):
#     print(index,item)

#--------------------------------------------------------------
# data = [1, 2, 3, 4, 5]
# if (n := len(data)) > 3:
#     print(f"List has {n} items.")

# a = 10
# b = 10
# c= 10
# print(id(a))
# print(id(b))
# print(id(c))

#--------------------------------------------------------------
# def muF(x):
#     return x*x*x

# numbers = [1, 2, 3, 4, 5]
# result = map(lambda num: num*num, numbers) # Returns a map object called as iterator
# result = list(map(lambda num: num*num, numbers)) # Converts the map object to a list

# print(result)
#--------------------------------------------------------------
import functools
# def add(accumulator, current):
#     print("accumulator =", accumulator, " current =", current)
#     return accumulator + current
# print(functools.reduce(add, [1, 2, 3, 4]))

#--------------------------------------------------------------
# people = [    
#     {"name": "Amol", "age": 31},    
#     {"name": "Rahul", "age": 22},    
#     {"name": "Pooja", "age": 28},
# ]

# def group(acc,curr):
#     if(curr['age'] > 25):
#         acc[curr['name']] = curr['age']
#     return acc

# result = functools.reduce(group, people, {})

# print(result)
#--------------------------------------------------------------
text = 'aqwerttreasddsacd'


def count(acc, curr):
    if(curr in acc):
        acc[curr] = acc[curr] + 1
    else:
        acc[curr] = 1
    return acc

res = functools.reduce(count, text, {})
print(res)
#--------------------------------------------------------------

