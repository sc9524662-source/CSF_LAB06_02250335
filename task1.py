# Linear Search
def linear_search(arr, target):
    """
    Perform linear search to find an element in a list
    Returns the index if found, else returns -1
    """
    for i in range(len(arr)):
        if arr[i] == target:
            return i  # Return index if found
    return -1  # Return -1 if not found

# Test the function
my_list = [10, 20, 30, 40, 50]
print(f"List: {my_list}")

try:
    element = int(input("Enter element to search: "))
    position = linear_search(my_list, element)
    
    if position != -1:
        print(f"Element found at position {position + 1}")
    else:
        print("Element not found")
except ValueError:
    print("Please enter a valid integer")