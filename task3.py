# Task 3: Selection Sort
def selection_sort(arr):
    """
    Sort a list in ascending order using selection sort algorithm
    Finds the minimum element and swaps it with the current position
    """
    n = len(arr)
    
    for i in range(n):
        # Find the index of minimum element in remaining unsorted array
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        
        # Swap the found minimum with the first element of unsorted part
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    
    return arr

# Test the function
original_list = [64, 25, 12, 22, 11]
print(f"Original List: {original_list}")

sorted_list = selection_sort(original_list.copy())
print(f"Sorted List: {sorted_list}")