"""
Basic Function Decorators
==========================

Decorators are functions that modify the behavior of other functions.
This module covers fundamental decorator patterns and usage.
"""

# Basic decorator that times function execution
def timing_decorator(func):
    """Decorator that measures and prints execution time."""
    import time
    
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"{func.__name__} took {end_time - start_time:.4f} seconds")
        return result
    
    return wrapper

# Decorator that logs function calls
def log_calls(func):
    """Decorator that logs when a function is called and its return value."""
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result}")
        return result
    
    return wrapper

# Decorator that counts function calls
def count_calls(func):
    """Decorator that counts how many times a function is called."""
    count = 0
    
    def wrapper(*args, **kwargs):
        nonlocal count
        count += 1
        print(f"{func.__name__} has been called {count} times")
        return func(*args, **kwargs)
    
    return wrapper

# Decorator that validates function arguments
def validate_types(**type_hints):
    """Decorator that validates argument types."""
    def decorator(func):
        def wrapper(*args, **kwargs):
            # Check positional arguments
            for i, (arg_name, expected_type) in enumerate(type_hints.items()):
                if i < len(args):
                    if not isinstance(args[i], expected_type):
                        raise TypeError(f"Argument {arg_name} must be {expected_type.__name__}")
            
            # Check keyword arguments
            for arg_name, value in kwargs.items():
                if arg_name in type_hints:
                    expected_type = type_hints[arg_name]
                    if not isinstance(value, expected_type):
                        raise TypeError(f"Argument {arg_name} must be {expected_type.__name__}")
            
            return func(*args, **kwargs)
        return wrapper
    return decorator

# Example functions using decorators
@timing_decorator
def slow_function():
    """Function that simulates slow computation."""
    import time
    time.sleep(0.1)
    return "Done!"

@log_calls
def add_numbers(a, b):
    """Simple addition function with logging."""
    return a + b

@count_calls
def greet(name):
    """Greeting function with call counting."""
    return f"Hello, {name}!"

@validate_types(x=int, y=int)
def multiply(x, y):
    """Multiplication function with type validation."""
    return x * y

# Real-world example: Cache decorator
def cache_results(func):
    """Decorator that caches function results."""
    cache = {}
    
    def wrapper(*args, **kwargs):
        # Create cache key
        key = str(args) + str(sorted(kwargs.items()))
        
        if key not in cache:
            cache[key] = func(*args, **kwargs)
            print(f"Cached new result for {key}")
        else:
            print(f"Using cached result for {key}")
        
        return cache[key]
    
    return wrapper

@cache_results
def fibonacci(n):
    """Calculate Fibonacci number with caching."""
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

if __name__ == "__main__":
    print("=== Basic Decorators Demo ===")
    
    # Test timing decorator
    result = slow_function()
    
    # Test logging decorator
    sum_result = add_numbers(5, 3)
    
    # Test call counting
    greet("Alice")
    greet("Bob")
    greet("Alice")
    
    # Test type validation
    try:
        product = multiply(4, 5)
        print(f"4 * 5 = {product}")
        
        # This should raise an error
        multiply("4", 5)
    except TypeError as e:
        print(f"Type error: {e}")
    
    # Test caching
    print(f"Fibonacci(10): {fibonacci(10)}")
    print(f"Fibonacci(10) again: {fibonacci(10)}")
