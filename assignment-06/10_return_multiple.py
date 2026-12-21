# Question 10: Return multiple values from a function. How does Python handle it?

def Calculate(value1, value2):
    add = value1 + value2
    sub = value1 - value2
    return add, sub

ret = Calculate(10, 4)
print(ret)
print(type(ret))

ans1, ans2 = Calculate(10, 4)
print("Addition is", ans1)
print("Substraction is", ans2)
