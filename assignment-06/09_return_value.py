# Question 9: What is a return value? What does a function return when there is no return statement?

def Square(no):
    return no * no

def Display():
    print("No return statement here")

print(Square(5))
ret = Display()
print(ret)
