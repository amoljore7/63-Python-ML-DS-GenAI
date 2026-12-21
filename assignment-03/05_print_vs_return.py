# Question 5: What is the difference between a function that prints a value and a function that returns it?

def Marvellous2(value):
    print("Accepted value is", value)   # only prints, returns nothing

def Marvellous3(value):
    return value + 1                    # sends value back to the caller

ret1 = Marvellous2(11)
ret2 = Marvellous3(11)
print("Return value of Marvellous2 is", ret1)
print("Return value of Marvellous3 is", ret2)
