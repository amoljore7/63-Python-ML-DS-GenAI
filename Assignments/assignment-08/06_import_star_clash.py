# Question 6: Why is from module import * not good? It can silently replace our own function.

def Square(no):
    return no * no

print(Square(4))

from m06_my_shapes import *      # silently replaces our Square

print(Square(4))
