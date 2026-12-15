"""
Fibonacci Sequence: 0,1,1,2,3,5,8,13,21,34
"""

n = 7

def fibonacci(n: int) -> int:
    #Check:
    if n <= 0:
        raise ValueError("n must be a positive integer (>=1)")
    if n <= 2:
        return n - 1
    return fibonacci(n-1) + fibonacci(n-2)

print(f"Position: {n}, fibonacci numer: {fibonacci(n)}")


#Finding sum of fibonacci requence: 
def sum_fibonacci(value) -> int:
    sum = 0
    fib_numbers = []
    for i in range(1,value+1,1):
        fib_value = fibonacci(i)
        fib_numbers.append(fib_value)
        sum += fib_value
    print("Fibonacci Sequence:", fib_numbers)
    return sum

print(f"Position: {n}, Sum of all the fibonacci numbers: {sum_fibonacci(n)}")