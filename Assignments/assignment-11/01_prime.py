# Question 1: Write a program which accepts one number and checks whether it is prime or not.
# Input: 11
# Output: Prime Number

def isPrime(no):
  print(no)
  if no <= 1:
    print('Number is not prime')
  else:
    for i in range(2, no):
      if(no % i) == 0:
        print('Number is not prime')
        break
    else:
      print('Number is prime')
    return


def main():
  no = int(input('Enter a number :'))
  isPrime(no)


if __name__ == '__main__':
  main()
