# Question 1: Why do we need functions instead of repeating the same code? Show it with an example.

# Without a function the same code is repeated; with a function it is written once
print("Hello Rahul")
print("Hello Pooja")
print("Hello Amit")

def Display(name):
    print("Hello", name)

Display("Rahul")
Display("Pooja")
Display("Amit")
