# Task 8: Queue Implementation with Linear Search

class Queue:
    """
    Queue implementation using list
    FIFO (First In, First Out) data structure
    """
    def __init__(self):
        self.items = []
    
    def enqueue(self, item):
        """Add an element to the rear of the queue"""
        self.items.append(item)
        print(f"Enqueued: {item}")
    
    def dequeue(self):
        """Remove and return the front element"""
        if not self.is_empty():
            return self.items.pop(0)
        return None
    
    def front(self):
        """Return the front element without removing it"""
        if not self.is_empty():
            return self.items[0]
        return None
    
    def rear(self):
        """Return the rear element without removing it"""
        if not self.is_empty():
            return self.items[-1]
        return None
    
    def is_empty(self):
        """Check if the queue is empty"""
        return len(self.items) == 0
    
    def size(self):
        """Return the number of elements in the queue"""
        return len(self.items)
    
    def display(self):
        """Display all elements in the queue"""
        print(f"Queue (front to rear): {self.items}")
    
    def linear_search(self, target):
        """
        Search for an element in the queue using linear search
        Returns the index if found, else returns -1
        """
        for i in range(len(self.items)):
            if self.items[i] == target:
                return i
        return -1

# Test the Queue with searching
def test_queue_searching():
    # Create a queue
    my_queue = Queue()
    
    # Insert elements
    print("--- Inserting elements to queue ---")
    my_queue.enqueue(10)
    my_queue.enqueue(20)
    my_queue.enqueue(30)
    my_queue.enqueue(40)
    my_queue.enqueue(50)
    
    print(f"\nQueue size: {my_queue.size()}")
    my_queue.display()
    
    # Search for elements
    print("\n--- Searching in queue ---")
    search_elements = [30, 60]
    
    for element in search_elements:
        position = my_queue.linear_search(element)
        if position != -1:
            print(f"Element {element} found at index {position} (position {position + 1})")
        else:
            print(f"Element {element} not found")
    
    # Demonstrate FIFO behavior
    print("\n--- Dequeuing elements (FIFO) ---")
    while not my_queue.is_empty():
        dequeued = my_queue.dequeue()
        print(f"Dequeued: {dequeued}")

# Run the test
test_queue_searching()