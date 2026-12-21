# Question 6: Can a function return another function? Show it.

def Outer():
    def Inner():
        print("Inside Inner")
    return Inner       # returns the function itself, without ()

ret = Outer()
ret()
