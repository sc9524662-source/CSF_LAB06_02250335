# Task 4: Trace Selection Sort (Display after each pass)
def selection_sort_with_trace(arr):
    """
    Selection sort that displays the list after each pass
    """
    n = len(arr)
    
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        
        # Swap elements
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
        
        # Display the list after each pass
        print(f"Pass {i + 1}: {arr}")
    
    return arr

# Test the function
my_list = [64, 25, 12, 22, 11]
print(f"Original List: {my_list}")
print("\nTracing Selection Sort:")
sorted_list = selection_sort_with_trace(my_list)