# Task 2: Indexed Search (Block Search)
import math

def indexed_search(arr, target):
    """
    Perform indexed/block search on a sorted list
    Creates index blocks and searches within the appropriate block
    """
    n = len(arr)
    if n == 0:
        return -1
    
    # Calculate block size (sqrt of array length)
    block_size = int(math.sqrt(n))
    
    # Create index blocks (store the first element of each block)
    index_blocks = []
    for i in range(0, n, block_size):
        index_blocks.append((i, arr[i]))  # (start_index, block_first_element)
    
    # Find which block might contain the target
    block_index = -1
    for i, (start_idx, block_value) in enumerate(index_blocks):
        if target <= block_value:
            block_index = i
            break
    
    # If target is greater than all block values, search the last block
    if block_index == -1:
        block_index = len(index_blocks) - 1
    
    # Determine the range to search within the block
    start = index_blocks[block_index][0]
    if block_index + 1 < len(index_blocks):
        end = index_blocks[block_index + 1][0]
    else:
        end = n
    
    # Linear search within the block
    for i in range(start, end):
        if arr[i] == target:
            return i
    
    return -1

# Test the function
my_list = [5, 10, 15, 20, 25, 30]
print(f"List: {my_list}")

try:
    element = int(input("Enter element: "))
    position = indexed_search(my_list, element)
    
    if position != -1:
        print(f"Element found at index {position}")
    else:
        print("Element not found")
except ValueError:
    print("Please enter a valid integer")
    