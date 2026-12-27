# Question 3: What happens if we change a global variable inside a function without the global keyword? (UnboundLocalError)

x = 100

def Fun():
    x = x + 1

Fun()
print(x)
