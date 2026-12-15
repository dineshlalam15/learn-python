import math

"""
Prime Number: Should only be divisible by 1 and itself. 
Primes start as: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29
2 is the only even prime number (exception).
"""

def check_prime(n)->bool:
    if (n<=1):
        return False
    elif n == 2:
        return True
    elif n%2 == 0: #If it is even, you can skip it. 
        return False
    else: 
        for i in range(3,int(math.sqrt(n))+1):
            if n % i == 0:
                return False
        return True

print(check_prime(11))

# Print first 10 prime numbers: 
def print_n_primenumbers(n)->list[int]:
    primes=[]
    start = 2   
    while len(primes) < n:
        if check_prime(start):
            primes.append(start)
        start += 1
    return primes
n = 10
print(f"First {n} prime numbers: {print_n_primenumbers(n)}")
        