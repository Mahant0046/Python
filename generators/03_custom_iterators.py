"""
Custom Iterators
==================

Custom iterators allow you to create objects that can be iterated over.
This module demonstrates how to implement the iterator protocol.
"""

# Basic custom iterator
class CountUp:
    """Iterator that counts up from a start value."""
    
    def __init__(self, start=1):
        self.current = start
    
    def __iter__(self):
        return self
    
    def __next__(self):
        value = self.current
        self.current += 1
        return value

# Iterator that yields even numbers
class EvenNumbers:
    """Iterator that yields even numbers."""
    
    def __init__(self, limit):
        self.limit = limit
        self.current = 2
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current > self.limit:
            raise StopIteration
        
        value = self.current
        self.current += 2
        return value

# Iterator that yields Fibonacci numbers
class Fibonacci:
    """Iterator that yields Fibonacci numbers."""
    
    def __init__(self, limit):
        self.limit = limit
        self.a, self.b = 0, 1
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.a > self.limit:
            raise StopIteration
        
        value = self.a
        self.a, self.b = self.b, self.a + self.b
        return value

# Iterator that yields powers of 2
class PowersOfTwo:
    """Iterator that yields powers of 2."""
    
    def __init__(self, max_exponent):
        self.max_exponent = max_exponent
        self.current_exponent = 0
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current_exponent > self.max_exponent:
            raise StopIteration
        
        value = 2 ** self.current_exponent
        self.current_exponent += 1
        return value

# Iterator that yields characters from a string
class CharacterIterator:
    """Iterator that yields characters from a string."""
    
    def __init__(self, text):
        self.text = text
        self.index = 0
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.index >= len(self.text):
            raise StopIteration
        
        char = self.text[self.index]
        self.index += 1
        return char

# Iterator that yields words from a text
class WordIterator:
    """Iterator that yields words from text."""
    
    def __init__(self, text):
        self.words = text.split()
        self.index = 0
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.index >= len(self.words):
            raise StopIteration
        
        word = self.words[self.index]
        self.index += 1
        return word

# Iterator that yields prime numbers
class PrimeIterator:
    """Iterator that yields prime numbers."""
    
    def __init__(self, limit):
        self.limit = limit
        self.current = 2
    
    def __iter__(self):
        return self
    
    def __next__(self):
        while self.current <= self.limit:
            if self._is_prime(self.current):
                prime = self.current
                self.current += 1
                return prime
            self.current += 1
        
        raise StopIteration
    
    def _is_prime(self, n):
        """Check if a number is prime."""
        if n < 2:
            return False
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                return False
        return True

# Real-world example: Database row iterator
class DatabaseRowIterator:
    """Iterator that simulates database rows."""
    
    def __init__(self, data):
        self.data = data
        self.index = 0
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.index >= len(self.data):
            raise StopIteration
        
        row = self.data[self.index]
        self.index += 1
        return row

# Real-world example: File line iterator
class FileLineIterator:
    """Iterator that yields lines from a file."""
    
    def __init__(self, filename):
        self.filename = filename
        self.file = None
    
    def __iter__(self):
        self.file = open(self.filename, 'r')
        return self
    
    def __next__(self):
        if self.file is None:
            raise StopIteration
        
        line = self.file.readline()
        if not line:
            self.file.close()
            self.file = None
            raise StopIteration
        
        return line.strip()

# Real-world example: Directory iterator
class DirectoryIterator:
    """Iterator that yields files in a directory."""
    
    def __init__(self, directory):
        import os
        self.directory = directory
        self.files = [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]
        self.index = 0
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.index >= len(self.files):
            raise StopIteration
        
        file = self.files[self.index]
        self.index += 1
        return file

# Real-world example: Date iterator
class DateIterator:
    """Iterator that yields dates."""
    
    def __init__(self, start_date, end_date):
        from datetime import datetime, timedelta
        self.start_date = start_date
        self.end_date = end_date
        self.current_date = start_date
        self.delta = timedelta(days=1)
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current_date > self.end_date:
            raise StopIteration
        
        date = self.current_date
        self.current_date += self.delta
        return date

# Real-world example: Stack iterator
class StackIterator:
    """Iterator that yields items from a stack (LIFO)."""
    
    def __init__(self, stack):
        self.stack = stack.copy()  # Create a copy to avoid modifying original
        self.index = len(self.stack) - 1
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.index < 0:
            raise StopIteration
        
        item = self.stack[self.index]
        self.index -= 1
        return item

# Real-world example: Circular iterator
class CircularIterator:
    """Iterator that cycles through items indefinitely."""
    
    def __init__(self, items):
        self.items = items
        self.index = 0
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if not self.items:
            raise StopIteration
        
        item = self.items[self.index]
        self.index = (self.index + 1) % len(self.items)
        return item

if __name__ == "__main__":
    print("=== Custom Iterators Demo ===")
    
    # Test basic count up iterator
    print("Count up iterator (first 5 numbers):")
    counter = CountUp(1)
    for i, num in enumerate(counter):
        print(f"  {num}")
        if i >= 4:  # Stop after 5 numbers
            break
    
    # Test even numbers iterator
    print("\nEven numbers up to 20:")
    even_iter = EvenNumbers(20)
    for even in even_iter:
        print(f"  {even}")
    
    # Test Fibonacci iterator
    print("\nFibonacci numbers up to 50:")
    fib_iter = Fibonacci(50)
    for fib in fib_iter:
        print(f"  {fib}")
    
    # Test powers of 2 iterator
    print("\nPowers of 2 up to 2^5:")
    powers_iter = PowersOfTwo(5)
    for power in powers_iter:
        print(f"  {power}")
    
    # Test character iterator
    print("\nCharacter iterator for 'Hello':")
    char_iter = CharacterIterator("Hello")
    for char in char_iter:
        print(f"  {char}")
    
    # Test word iterator
    print("\nWord iterator for 'Hello World Python':")
    word_iter = WordIterator("Hello World Python")
    for word in word_iter:
        print(f"  {word}")
    
    # Test prime iterator
    print("\nPrime numbers up to 30:")
    prime_iter = PrimeIterator(30)
    for prime in prime_iter:
        print(f"  {prime}")
    
    # Test database row iterator
    print("\nDatabase row iterator:")
    data = [
        {"id": 1, "name": "Alice", "age": 25},
        {"id": 2, "name": "Bob", "age": 30},
        {"id": 3, "name": "Charlie", "age": 35}
    ]
    db_iter = DatabaseRowIterator(data)
    for row in db_iter:
        print(f"  {row}")
    
    # Test stack iterator
    print("\nStack iterator:")
    stack = [1, 2, 3, 4, 5]
    stack_iter = StackIterator(stack)
    for item in stack_iter:
        print(f"  {item}")
    
    # Test circular iterator (limited)
    print("\nCircular iterator (first 8 items from ['A', 'B', 'C']):")
    circular_iter = CircularIterator(['A', 'B', 'C'])
    for i, item in enumerate(circular_iter):
        print(f"  {item}")
        if i >= 7:  # Stop after 8 items
            break
