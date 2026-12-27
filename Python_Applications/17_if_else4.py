
age = int(input('Enter your age: '))

if((age >= 0) and (age <=10)):
    print('Ticket is: free')
elif(age >= 11 and age <=40):
    print('Ticket is: 1000')
elif(age >= 41 and age <=65):
    print('Ticket is: 700')
else:
    print('Ticket is: 500')