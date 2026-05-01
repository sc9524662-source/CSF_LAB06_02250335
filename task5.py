# Task 5: Factorial - Iterative vs Recursive

def factorial_iterative(n):
    """
    Calculate factorial using iteration (loop)
    """
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

def factorial_recursive(n):
    """
    Calculate factorial using recursion
    Base case: factorial(0) = 1, factorial(1) = 1
    Recursive case: n! = n * (n-1)!
    """
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n <= 1:
        return 1
    return n * factorial_recursive(n - 1)

# Test the functions
try:
    number = int(input("Enter number: "))
    
    iterative_result = factorial_iterative(number)
    recursive_result = factorial_recursive(number)
    
    print(f"Iterative factorial = {iterative_result}")
    print(f"Recursive factorial = {recursive_result}")
except ValueError as e:
    print(f"Error: {e}")