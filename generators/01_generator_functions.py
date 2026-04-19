"""
Generator Functions
====================

Generator functions are special functions that use 'yield' to produce sequences.
They are memory-efficient and can represent infinite sequences.
"""

# Basic generator function
def count_up_to(n):
    """Generator that counts from 1 to n."""
    count = 1
    while count <= n:
        yield count
        count += 1

# Generator that yields squares
def squares_up_to(n):
    """Generator that yields squares up to n."""
    for i in range(1, n + 1):
        yield i * i

# Generator that filters even numbers
def even_numbers(numbers):
    """Generator that yields only even numbers from a sequence."""
    for num in numbers:
        if num % 2 == 0:
            yield num

# Generator that yields Fibonacci numbers
def fibonacci_generator(limit):
    """Generate Fibonacci numbers up to limit."""
    a, b = 0, 1
    while a <= limit:
        yield a
        a, b = b, a + b

# Generator that yields prime numbers
def prime_numbers(limit):
    """Generate prime numbers up to limit."""
    def is_prime(n):
        if n < 2:
            return False
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                return False
        return True
    
    for num in range(2, limit + 1):
        if is_prime(num):
            yield num

# Generator with multiple yields
def process_data(data):
    """Process data and yield intermediate results."""
    print("Starting data processing...")
    
    # Yield original data
    yield f"Original: {data}"
    
    # Yield processed data
    processed = [item * 2 for item in data]
    yield f"Doubled: {processed}"
    
    # Yield summary
    total = sum(processed)
    yield f"Total: {total}"

# Generator that reads file line by line
def read_file_lines(filename):
    """Generator that reads file line by line."""
    try:
        with open(filename, 'r') as file:
            for line in file:
                yield line.strip()
    except FileNotFoundError:
        print(f"File {filename} not found")
        yield None

# Infinite generator
def infinite_counter(start=1):
    """Generator that counts infinitely."""
    count = start
    while True:
        yield count
        count += 1

# Generator that yields combinations
def combinations(items, r):
    """Generate all combinations of items of length r."""
    if r == 0:
        yield []
    elif r > len(items):
        yield None
    else:
        for i in range(len(items)):
            for combo in combinations(items[i+1:], r-1):
                yield [items[i]] + combo

# Real-world example: Temperature sensor data
def temperature_sensor():
    """Simulate temperature sensor readings."""
    import random
    import time
    
    base_temp = 20.0
    while True:
        # Simulate temperature fluctuation
        temp = base_temp + random.uniform(-5, 5)
        yield f"Temperature: {temp:.1f}°C"
        time.sleep(1)  # Simulate sensor delay

# Real-world example: Stock price generator
def stock_prices(initial_price=100, volatility=0.02):
    """Generate simulated stock prices."""
    import random
    
    current_price = initial_price
    while True:
        # Simulate price change
        change = random.uniform(-volatility, volatility) * current_price
        current_price += change
        yield round(current_price, 2)

# Real-world example: Log file parser
def parse_log_file(filename):
    """Parse log file and yield structured data."""
    import re
    
    log_pattern = r'(\d{4}-\d{2}-\d{2}) (\d{2}:\d{2}:\d{2}) (\w+) (.*)'
    
    for line in read_file_lines(filename):
        if line and line != "None":
            match = re.match(log_pattern, line)
            if match:
                date, time, level, message = match.groups()
                yield {
                    'date': date,
                    'time': time,
                    'level': level,
                    'message': message
                }

if __name__ == "__main__":
    print("=== Generator Functions Demo ===")
    
    # Test basic generator
    print("Counting to 5:")
    for num in count_up_to(5):
        print(f"  {num}")
    
    # Test squares generator
    print("\nSquares up to 10:")
    for square in squares_up_to(10):
        print(f"  {square}")
    
    # Test even numbers generator
    numbers = list(range(1, 21))
    print(f"\nEven numbers from {numbers}:")
    for even in even_numbers(numbers):
        print(f"  {even}")
    
    # Test Fibonacci generator
    print("\nFibonacci numbers up to 50:")
    for fib in fibonacci_generator(50):
        print(f"  {fib}")
    
    # Test prime numbers generator
    print("\nPrime numbers up to 30:")
    for prime in prime_numbers(30):
        print(f"  {prime}")
    
    # Test process data generator
    print("\nProcessing data [1, 2, 3]:")
    data = [1, 2, 3]
    for result in process_data(data):
        print(f"  {result}")
    
    # Test combinations generator
    print("\nCombinations of [1, 2, 3] of length 2:")
    for combo in combinations([1, 2, 3], 2):
        if combo:
            print(f"  {combo}")
    
    # Test infinite generator (limited)
    print("\nFirst 5 numbers from infinite counter:")
    counter = infinite_counter(10)
    for i, num in enumerate(counter):
        print(f"  {num}")
        if i >= 4:  # Stop after 5 numbers
            break
    
    # Test stock prices generator (limited)
    print("\nFirst 5 stock prices:")
    stock_gen = stock_prices(100, 0.05)
    for i, price in enumerate(stock_gen):
        print(f"  ${price}")
        if i >= 4:  # Stop after 5 prices
            break
