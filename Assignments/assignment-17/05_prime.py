# Question 5: Accept one number and check whether it is prime or not.
# Input : 5   Output : It is Prime Number

def isPrime(no):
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
