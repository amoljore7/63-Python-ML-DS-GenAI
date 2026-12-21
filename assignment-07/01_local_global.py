# Question 1: Show a local variable and a global variable. (The last line gives NameError because y is local.)

x = 100        # global variable

def Fun():
    y = 10     # local variable
    print(x)   # global can be read inside
    print(y)

Fun()
print(x)
print(y)       # y exists only inside Fun()
