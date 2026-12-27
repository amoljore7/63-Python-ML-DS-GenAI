def area(radius, PI=3.14):
    result = None
    result = PI * radius * radius
    return result

def main():
    ans=area(10.5) # positionals
    print(ans)

    ans = area(10.5, 7.5) #1st positionals & 2nd args will default
    print(ans)

    ans = area(PI=7.5, radius=10.5) # keyword
    print(ans)

if __name__ == '__main__':
    main()