# Task 7: Stack Implementation with Selection Sort

class Stack:
    """
    Stack implementation using list
    LIFO (Last In, First Out) data structure
    """
    def __init__(self):
        self.items = []
    
    def push(self, item):
        """Add an element to the top of the stack"""
        self.items.append(item)
        print(f"Pushed: {item}")
    
    def pop(self):
        """Remove and return the top element"""
        if not self.is_empty():
            return self.items.pop()
        return None
    
    def peek(self):
        """Return the top element without removing it"""
        if not self.is_empty():
            return self.items[-1]
        return None
    
    def is_empty(self):
        """Check if the stack is empty"""
        return len(self.items) == 0
    
    def size(self):
        """Return the number of elements in the stack"""
        return len(self.items)
    
    def display(self):
        """Display all elements in the stack"""
        print(f"Stack (top to bottom): {self.items[::-1]}")
    
    def to_list(self):
        """Convert stack to list"""
        return self.items.copy()
    
    def selection_sort_stack(self):
        """
        Convert stack to list and apply selection sort
        Then reconstruct the stack
        """
        # Convert to list
        temp_list = self.to_list()
        
        # Apply selection sort
        n = len(temp_list)
        for i in range(n):
            min_idx = i
            for j in range(i + 1, n):
                if temp_list[j] < temp_list[min_idx]:
                    min_idx = j
            temp_list[i], temp_list[min_idx] = temp_list[min_idx], temp_list[i]
        
        # Rebuild stack (reconstruct to maintain order)
        self.items = temp_list.copy()
        return temp_list

# Test the Stack with sorting
def test_stack_sorting():
    # Create a stack
    my_stack = Stack()
    
    # Push elements
    print("--- Pushing elements to stack ---")
    my_stack.push(64)
    my_stack.push(25)
    my_stack.push(12)
    my_stack.push(22)
    my_stack.push(11)
    
    print(f"\nStack size: {my_stack.size()}")
    my_stack.display()
    
    # Convert to list and sort
    print("\n--- Sorting stack using selection sort ---")
    sorted_list = my_stack.selection_sort_stack()
    print(f"Sorted list: {sorted_list}")
    
    print("\n--- Stack after sorting ---")
    my_stack.display()
    
    # Demonstrate LIFO behavior after sorting
    print("\n--- Popping elements (LIFO) ---")
    while not my_stack.is_empty():
        popped = my_stack.pop()
        print(f"Popped: {popped}")

# Run the test
test_stack_sorting()