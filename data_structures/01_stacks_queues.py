"""
Stacks and Queues
==================

Linear data structures that follow specific order principles.
Stacks follow LIFO (Last In, First Out), Queues follow FIFO (First In, First Out).
"""

# Stack implementation
class Stack:
    """Stack data structure (LIFO)."""
    
    def __init__(self):
        self.items = []
    
    def push(self, item):
        """Add item to top of stack."""
        self.items.append(item)
        print(f"Pushed: {item}")
    
    def pop(self):
        """Remove and return top item."""
        if self.is_empty():
            print("Stack is empty!")
            return None
        
        item = self.items.pop()
        print(f"Popped: {item}")
        return item
    
    def peek(self):
        """Return top item without removing."""
        if self.is_empty():
            return None
        return self.items[-1]
    
    def is_empty(self):
        """Check if stack is empty."""
        return len(self.items) == 0
    
    def size(self):
        """Get stack size."""
        return len(self.items)

# Queue implementation
class Queue:
    """Queue data structure (FIFO)."""
    
    def __init__(self):
        self.items = []
    
    def enqueue(self, item):
        """Add item to back of queue."""
        self.items.append(item)
        print(f"Enqueued: {item}")
    
    def dequeue(self):
        """Remove and return front item."""
        if self.is_empty():
            print("Queue is empty!")
            return None
        
        item = self.items.pop(0)
        print(f"Dequeued: {item}")
        return item
    
    def front(self):
        """Return front item without removing."""
        if self.is_empty():
            return None
        return self.items[0]
    
    def is_empty(self):
        """Check if queue is empty."""
        return len(self.items) == 0
    
    def size(self):
        """Get queue size."""
        return len(self.items)

# Real-world example: Browser history using Stack
def browser_history_demo():
    """Demonstrate browser history using stack."""
    print("=== Browser History Demo ===")
    history = Stack()
    
    # Simulate browsing
    history.push("google.com")
    history.push("github.com")
    history.push("stackoverflow.com")
    
    print(f"Current page: {history.peek()}")
    history.pop()  # Go back
    print(f"Went back to: {history.peek()}")
    history.pop()  # Go back again
    print(f"Went back to: {history.peek()}")

# Real-world example: Print queue using Queue
def print_queue_demo():
    """Demonstrate print queue using queue."""
    print("\n=== Print Queue Demo ===")
    print_queue = Queue()
    
    # Add print jobs
    print_queue.enqueue("Document1.pdf")
    print_queue.enqueue("Image.jpg")
    print_queue.enqueue("Report.docx")
    
    # Process print jobs
    while not print_queue.is_empty():
        job = print_queue.dequeue()
        print(f"Printing: {job}")

if __name__ == "__main__":
    browser_history_demo()
    print_queue_demo()
