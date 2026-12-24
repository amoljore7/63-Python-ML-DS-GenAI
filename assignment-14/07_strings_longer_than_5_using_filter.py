# Question 7: Write a lambda function using filter() which accepts a list of strings and returns a list of strings having length greater than 5.
# len() gives the length of a string, like .length in JavaScript.

def main():
    size = int(input('Enter number of list string : '))
    data = list()

    for i in range(size):
        text = input()
        data.append(text)

    res = list(filter(lambda txt: len(txt) > 5,data ))
    print('List of string greater than 5 : ', res)

if(__name__ == '__main__'):
    main()
