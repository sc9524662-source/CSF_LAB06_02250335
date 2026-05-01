# Task 6: Fibonacci Comparison with call counting

# Global counter for recursive calls
recursive_call_count = 0

def fibonacci_iterative(n):
    """
    Calculate Fibonacci number using iteration
    F(0) = 0, F(1) = 1, F(n) = F(n-1) + F(n-2)
    """
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

def fibonacci_recursive(n):
    """
    Calculate Fibonacci number using recursion
    Counts the number of recursive calls
    """
    global recursive_call_count
    recursive_call_count += 1
    
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)

# Test and compare
def compare_fibonacci():
    try:
        n = int(input("Enter Fibonacci term position (n): "))
        
        # Iterative approach
        iterative_result = fibonacci_iterative(n)
        
        # Recursive approach with counting
        global recursive_call_count
        recursive_call_count = 0
        recursive_result = fibonacci_recursive(n)
        
        print(f"\n--- Results for F({n}) ---")
        print(f"Iterative Fibonacci = {iterative_result}")
        print(f"Recursive Fibonacci = {recursive_result}")
        print(f"Number of recursive calls: {recursive_call_count}")
        
        # Efficiency comparison
        print(f"\n--- Efficiency Analysis ---")
        print(f"Iterative: O(n) time, O(1) space")
        print(f"Recursive: O(2^n) time, O(n) space")
        
        if n > 30:
            print("WARNING: Recursive approach becomes extremely slow for n > 30!")
            
    except ValueError:
        print("Please enter a valid integer")

# Run the comparison
compare_fibonacci()