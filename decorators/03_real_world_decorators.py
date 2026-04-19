"""
Real-World Decorator Applications
===================================

Practical decorator examples for common programming scenarios.
These demonstrate how decorators solve real problems in software development.
"""

# Authentication decorator for web applications
def authenticate_user(func):
    """Decorator that simulates user authentication."""
    def wrapper(*args, **kwargs):
        # Simulate checking if user is logged in
        user_logged_in = kwargs.get('user_logged_in', False)
        
        if not user_logged_in:
            raise PermissionError("Please log in to access this resource")
        
        return func(*args, **kwargs)
    return wrapper

# Input sanitization decorator
def sanitize_input(func):
    """Decorator that sanitizes string inputs."""
    def wrapper(*args, **kwargs):
        sanitized_args = []
        for arg in args:
            if isinstance(arg, str):
                # Remove HTML tags and extra whitespace
                import re
                clean_arg = re.sub(r'<[^>]+>', '', arg)
                clean_arg = ' '.join(clean_arg.split())
                sanitized_args.append(clean_arg)
            else:
                sanitized_args.append(arg)
        
        sanitized_kwargs = {}
        for key, value in kwargs.items():
            if isinstance(value, str):
                import re
                clean_value = re.sub(r'<[^>]+>', '', value)
                clean_value = ' '.join(clean_value.split())
                sanitized_kwargs[key] = clean_value
            else:
                sanitized_kwargs[key] = value
        
        return func(*sanitized_args, **sanitized_kwargs)
    return wrapper

# Performance monitoring decorator
def monitor_performance(func):
    """Decorator that monitors function performance metrics."""
    import time
    import psutil
    import os
    
    def wrapper(*args, **kwargs):
        process = psutil.Process(os.getpid())
        
        # Record initial metrics
        start_time = time.time()
        start_memory = process.memory_info().rss / 1024 / 1024  # MB
        
        result = func(*args, **kwargs)
        
        # Record final metrics
        end_time = time.time()
        end_memory = process.memory_info().rss / 1024 / 1024  # MB
        
        print(f"Performance for {func.__name__}:")
        print(f"  Execution time: {end_time - start_time:.4f} seconds")
        print(f"  Memory usage: {end_memory - start_memory:.2f} MB")
        
        return result
    return wrapper

# Error handling decorator
def handle_errors(error_type=Exception, default_return=None):
    """Decorator that handles specific types of errors."""
    def decorator(func):
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except error_type as e:
                print(f"Error in {func.__name__}: {e}")
                return default_return
        return wrapper
    return decorator

# Cache with expiration decorator
def cache_with_expiration(expiration_seconds=300):
    """Decorator that caches results with expiration time."""
    import time
    
    def decorator(func):
        cache = {}
        
        def wrapper(*args, **kwargs):
            key = str(args) + str(sorted(kwargs.items()))
            current_time = time.time()
            
            # Check if cache exists and is not expired
            if key in cache:
                cached_result, cached_time = cache[key]
                if current_time - cached_time < expiration_seconds:
                    print(f"Using cached result for {func.__name__}")
                    return cached_result
            
            # Calculate and cache new result
            result = func(*args, **kwargs)
            cache[key] = (result, current_time)
            print(f"Cached new result for {func.__name__}")
            return result
        return wrapper
    return decorator

# Example functions using real-world decorators
@authenticate_user
def view_profile(user_id, user_logged_in=False):
    """View user profile (requires authentication)."""
    profiles = {
        1: {"name": "Alice", "email": "alice@example.com"},
        2: {"name": "Bob", "email": "bob@example.com"}
    }
    return profiles.get(user_id, "User not found")

@sanitize_input
def create_comment(post_id, comment_text, author_name):
    """Create comment with sanitized input."""
    print(f"Creating comment on post {post_id}:")
    print(f"  Author: {author_name}")
    print(f"  Comment: {comment_text}")
    return "Comment created successfully"

@monitor_performance
def data_processing(data):
    """Process large dataset with performance monitoring."""
    import random
    result = []
    for item in data:
        # Simulate processing
        processed = item * random.randint(1, 10)
        result.append(processed)
    return result

@handle_errors(ValueError, default_return=0)
def calculate_average(numbers):
    """Calculate average with error handling."""
    if not numbers:
        raise ValueError("Cannot calculate average of empty list")
    return sum(numbers) / len(numbers)

@cache_with_expiration(expiration_seconds=5)
def expensive_calculation(x, y):
    """Expensive calculation with caching."""
    import time
    time.sleep(1)  # Simulate expensive operation
    result = x ** y
    print(f"Calculated {x}^{y} = {result}")
    return result

# Real-world example: API endpoint decorator
def api_endpoint(method="GET"):
    """Decorator that simulates API endpoint handling."""
    def decorator(func):
        def wrapper(*args, **kwargs):
            request_method = kwargs.get('method', 'GET')
            
            if request_method.upper() != method.upper():
                raise ValueError(f"Method {request_method} not allowed")
            
            print(f"API Endpoint: {func.__name__} [{method}]")
            return func(*args, **kwargs)
        return wrapper
    return decorator

@api_endpoint(method="POST")
def create_user(username, email, method="GET"):
    """Create user API endpoint."""
    print(f"Creating user: {username} ({email})")
    return {"id": 123, "username": username, "email": email}

# Real-world example: Logging decorator
def log_to_file(log_file="app.log"):
    """Decorator that logs function calls to file."""
    import datetime
    
    def decorator(func):
        def wrapper(*args, **kwargs):
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            log_message = f"[{timestamp}] {func.__name__} called with args={args}, kwargs={kwargs}\n"
            
            with open(log_file, 'a') as f:
                f.write(log_message)
            
            return func(*args, **kwargs)
        return wrapper
    return decorator

@log_to_file("user_actions.log")
def user_action(action, user_id):
    """Log user actions."""
    print(f"User {user_id} performed action: {action}")
    return f"Action {action} recorded for user {user_id}"

if __name__ == "__main__":
    print("=== Real-World Decorators Demo ===")
    
    # Test authentication
    try:
        profile = view_profile(1, user_logged_in=False)
    except PermissionError as e:
        print(f"Authentication error: {e}")
    
    profile = view_profile(1, user_logged_in=True)
    print(f"Profile: {profile}")
    
    # Test input sanitization
    print("\nTesting input sanitization:")
    result = create_comment(1, "<script>alert('xss')</script>   Hello   world!   ", "Alice")
    print(result)
    
    # Test performance monitoring
    print("\nTesting performance monitoring:")
    data = list(range(1000))
    processed = data_processing(data)
    print(f"Processed {len(processed)} items")
    
    # Test error handling
    print("\nTesting error handling:")
    avg1 = calculate_average([1, 2, 3, 4, 5])
    print(f"Average: {avg1}")
    
    avg2 = calculate_average([])
    print(f"Average of empty list: {avg2}")
    
    # Test caching with expiration
    print("\nTesting cache with expiration:")
    result1 = expensive_calculation(2, 3)
    result2 = expensive_calculation(2, 3)  # Should use cache
    
    import time
    time.sleep(6)  # Wait for cache to expire
    result3 = expensive_calculation(2, 3)  # Should recalculate
    
    # Test API endpoint
    print("\nTesting API endpoint:")
    try:
        user = create_user("john", "john@example.com", method="POST")
        print(f"Created user: {user}")
    except ValueError as e:
        print(f"API error: {e}")
    
    # Test logging
    print("\nTesting logging:")
    user_action("login", 123)
    user_action("logout", 123)
