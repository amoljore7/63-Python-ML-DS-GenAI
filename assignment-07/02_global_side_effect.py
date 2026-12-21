# Question 2: Why are many global variables risky? Here every function can change the same global variable.

# any function can change a global variable, so it is hard to find who changed it
count = 0

def Add():
    global count
    count = count + 1

def Reset():
    global count
    count = 0

Add()
Add()
Reset()
print(count)
