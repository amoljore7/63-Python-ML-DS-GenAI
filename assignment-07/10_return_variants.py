# Question 10: Difference between return x, return x, y and return (alone).

def Fun1(x):
    return x

def Fun2(x, y):
    return x, y

def Fun3():
    return

print(Fun1(10))
print(Fun2(10, 20))
print(Fun3())
print(type(Fun1(10)), type(Fun2(10, 20)), type(Fun3()))
