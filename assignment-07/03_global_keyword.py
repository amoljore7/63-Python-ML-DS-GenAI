# Question 3: Change a global variable inside a function using the global keyword.

x = 100

def Fun():
    global x
    x = x + 1

Fun()
print(x)
