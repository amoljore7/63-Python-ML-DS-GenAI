def area(radius, PI):
    result = None
    result = PI * radius * radius
    return result

def main():
    ans = area(10.5,3.14) # positional args
    print(ans)

    ans = area(PI = 3.14,radius=10.5) #Keyword args
    print(ans)

if __name__ == '__main__':
    main()