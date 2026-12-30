# Module used by 05_sum_of_primes.py

def ChkPrime(no):
    if(no <= 1):
        return False

    for i in range(2, no):
        if(no % i == 0):
            return False

    return True
