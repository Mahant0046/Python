"""
Hash Tables and Priority Queues
================================

Hash tables provide O(1) average time complexity for insert, delete, and search.
Priority queues are specialized queues that process elements based on priority.
"""

# Hash Table implementation
class HashTable:
    """Simple hash table implementation using chaining."""
    
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(size)]
    
    def _hash_function(self, key):
        """Hash function to determine index."""
        return hash(key) % self.size
    
    def insert(self, key, value):
        """Insert key-value pair."""
        index = self._hash_function(key)
        
        # Check if key already exists
        for i, (k, v) in enumerate(self.table[index]):
            if k == key:
                self.table[index][i] = (key, value)
                print(f"Updated {key}: {value}")
                return
        
        self.table[index].append((key, value))
        print(f"Inserted {key}: {value}")
    
    def get(self, key):
        """Get value by key."""
        index = self._hash_function(key)
        
        for k, v in self.table[index]:
            if k == key:
                return v
        return None
    
    def remove(self, key):
        """Remove key-value pair."""
        index = self._hash_function(key)
        
        for i, (k, v) in enumerate(self.table[index]):
            if k == key:
                self.table[index].pop(i)
                print(f"Removed {key}")
                return True
        return False
    
    def display(self):
        """Display hash table."""
        print("\nHash Table:")
        for i, bucket in enumerate(self.table):
            if bucket:
                print(f"  {i}: {bucket}")

# Priority Queue implementation
class PriorityQueue:
    """Priority queue using min-heap."""
    
    def __init__(self):
        self.heap = []
    
    def enqueue(self, item, priority):
        """Add item with priority."""
        self.heap.append((priority, item))
        self.heap.sort()  # Simple implementation
        print(f"Enqueued: {item} (priority: {priority})")
    
    def dequeue(self):
        """Remove and return highest priority item."""
        if not self.heap:
            print("Priority queue is empty!")
            return None
        
        priority, item = self.heap.pop(0)
        print(f"Dequeued: {item} (priority: {priority})")
        return item
    
    def peek(self):
        """Return highest priority item without removing."""
        if not self.heap:
            return None
        return self.heap[0][1]
    
    def is_empty(self):
        """Check if priority queue is empty."""
        return len(self.heap) == 0

# Real-world example: Student database
def student_database_demo():
    """Demonstrate hash table for student records."""
    print("=== Student Database Demo ===")
    db = HashTable()
    
    # Insert student records
    db.insert("Alice", {"age": 20, "grade": "A"})
    db.insert("Bob", {"age": 21, "grade": "B"})
    db.insert("Charlie", {"age": 19, "grade": "A"})
    
    db.display()
    
    # Retrieve student information
    alice_info = db.get("Alice")
    print(f"Alice's info: {alice_info}")
    
    # Update student record
    db.insert("Alice", {"age": 20, "grade": "A+"})
    
    # Remove student
    db.remove("Bob")
    db.display()

# Real-world example: Emergency room triage
def emergency_room_demo():
    """Demonstrate priority queue for ER triage."""
    print("\n=== Emergency Room Triage Demo ===")
    er_queue = PriorityQueue()
    
    # Add patients with priority (lower number = higher priority)
    er_queue.enqueue("Heart attack", 1)
    er_queue.enqueue("Broken arm", 3)
    er_queue.enqueue("Stroke", 1)
    er_queue.enqueue("Headache", 4)
    er_queue.enqueue("Chest pain", 2)
    
    # Treat patients in priority order
    while not er_queue.is_empty():
        patient = er_queue.dequeue()
        print(f"Treating: {patient}")

# Real-world example: Task scheduler
def task_scheduler_demo():
    """Demonstrate task scheduling with priority queue."""
    print("\n=== Task Scheduler Demo ===")
    scheduler = PriorityQueue()
    
    # Add tasks with priority
    scheduler.enqueue("Database backup", 2)
    scheduler.enqueue("Security patch", 1)
    scheduler.enqueue("Log cleanup", 3)
    scheduler.enqueue("System update", 1)
    
    # Execute tasks in priority order
    while not scheduler.is_empty():
        task = scheduler.dequeue()
        print(f"Executing: {task}")

if __name__ == "__main__":
    student_database_demo()
    emergency_room_demo()
    task_scheduler_demo()
