"""
Decorators with Arguments
==========================

Advanced decorator patterns that accept parameters.
These allow for more flexible and configurable decorators.
"""

# Decorator that repeats function execution
def repeat(times):
    """Decorator that repeats function execution specified number of times."""
    def decorator(func):
        def wrapper(*args, **kwargs):
            results = []
            for i in range(times):
                print(f"Execution {i + 1}/{times}")
                result = func(*args, **kwargs)
                results.append(result)
            return results
        return wrapper
    return decorator

# Decorator that adds delay before function execution
def delay(seconds):
    """Decorator that delays function execution."""
    import time
    
    def decorator(func):
        def wrapper(*args, **kwargs):
            print(f"Waiting {seconds} seconds before executing...")
            time.sleep(seconds)
            return func(*args, **kwargs)
        return wrapper
    return decorator

# Decorator that restricts function access to certain users
def require_permission(permission):
    """Decorator that checks if user has required permission."""
    def decorator(func):
        def wrapper(*args, **kwargs):
            # Simulate user permission check
            user_permissions = kwargs.get('user_permissions', [])
            
            if permission in user_permissions:
                return func(*args, **kwargs)
            else:
                raise PermissionError(f"Permission '{permission}' required")
        return wrapper
    return decorator

# Decorator that limits function execution rate
def rate_limit(calls_per_minute):
    """Decorator that limits function calls per minute."""
    import time
    call_times = []
    
    def decorator(func):
        def wrapper(*args, **kwargs):
            nonlocal call_times
            current_time = time.time()
            
            # Remove calls older than 1 minute
            call_times = [t for t in call_times if current_time - t < 60]
            
            if len(call_times) >= calls_per_minute:
                raise Exception(f"Rate limit exceeded: {calls_per_minute} calls per minute")
            
            call_times.append(current_time)
            return func(*args, **kwargs)
        return wrapper
    return decorator

# Decorator that validates input values
def validate_range(min_value, max_value):
    """Decorator that validates numeric input within range."""
    def decorator(func):
        def wrapper(*args, **kwargs):
            # Check positional arguments
            for i, arg in enumerate(args):
                if isinstance(arg, (int, float)):
                    if not (min_value <= arg <= max_value):
                        raise ValueError(f"Argument {i} must be between {min_value} and {max_value}")
            
            # Check keyword arguments
            for key, value in kwargs.items():
                if isinstance(value, (int, float)):
                    if not (min_value <= value <= max_value):
                        raise ValueError(f"Argument {key} must be between {min_value} and {max_value}")
            
            return func(*args, **kwargs)
        return wrapper
    return decorator

# Example functions using argument decorators
@repeat(3)
def calculate_square(x):
    """Calculate square of a number, repeated 3 times."""
    return x * x

@delay(2)
def send_email(to, subject, message):
    """Simulate sending email with delay."""
    print(f"Sending email to {to}: {subject}")
    return "Email sent successfully"

@require_permission("admin")
def delete_user(username, user_permissions=None):
    """Delete user (requires admin permission)."""
    print(f"User {username} deleted successfully")
    return True

@rate_limit(5)
def api_call(endpoint):
    """Simulate API call with rate limiting."""
    print(f"Making API call to {endpoint}")
    return f"Response from {endpoint}"

@validate_range(1, 100)
def calculate_discount(price, percentage):
    """Calculate discount with validation."""
    discount = price * (percentage / 100)
    return price - discount

# Real-world example: Retry decorator
def retry(max_attempts=3, delay_seconds=1):
    """Decorator that retries function on failure."""
    import time
    
    def decorator(func):
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts - 1:
                        raise e
                    print(f"Attempt {attempt + 1} failed: {e}. Retrying in {delay_seconds} seconds...")
                    time.sleep(delay_seconds)
        return wrapper
    return decorator

@retry(max_attempts=3, delay_seconds=1)
def unstable_function():
    """Function that might fail."""
    import random
    if random.random() < 0.7:  # 70% chance of failure
        raise Exception("Random failure occurred")
    return "Success!"

if __name__ == "__main__":
    print("=== Decorators with Arguments Demo ===")
    
    # Test repeat decorator
    print("\nTesting repeat decorator:")
    squares = calculate_square(4)
    print(f"Results: {squares}")
    
    # Test delay decorator
    print("\nTesting delay decorator:")
    result = send_email("user@example.com", "Hello", "Test message")
    print(result)
    
    # Test permission decorator
    print("\nTesting permission decorator:")
    try:
        delete_user("john", user_permissions=["user"])
    except PermissionError as e:
        print(f"Permission denied: {e}")
    
    # Test rate limiting
    print("\nTesting rate limiting:")
    try:
        for i in range(7):
            api_call(f"/api/data/{i}")
    except Exception as e:
        print(f"Rate limit: {e}")
    
    # Test range validation
    print("\nTesting range validation:")
    try:
        discounted_price = calculate_discount(100, 15)
        print(f"Discounted price: ${discounted_price}")
        
        # This should fail
        calculate_discount(100, 150)
    except ValueError as e:
        print(f"Validation error: {e}")
    
    # Test retry decorator
    print("\nTesting retry decorator:")
    try:
        result = unstable_function()
        print(f"Result: {result}")
    except Exception as e:
        print(f"All attempts failed: {e}")
