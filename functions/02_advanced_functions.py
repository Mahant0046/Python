"""
Advanced Functions
==================

Advanced function concepts including closures, decorators, and functional programming.
These concepts enable more powerful and flexible function usage.
"""

# Closures and nested functions
def outer_function(x):
    """Function with closure."""
    def inner_function(y):
        """Inner function that accesses outer variable."""
        return x + y
    return inner_function

# Function factory
def create_multiplier(factor):
    """Factory function that creates multiplier functions."""
    def multiplier(number):
        return number * factor
    return multiplier

# Higher-order function
def apply_operation(func, x, y):
    """Apply a function to two arguments."""
    return func(x, y)

# Lambda functions
def lambda_examples():
    """Demonstrate lambda function usage."""
    print("=== Lambda Examples ===")
    
    # Basic lambda
    add = lambda x, y: x + y
    print(f"Lambda add: {add(5, 3)}")
    
    # Lambda with built-in functions
    numbers = [1, 2, 3, 4, 5]
    squares = list(map(lambda x: x ** 2, numbers))
    print(f"Squares: {squares}")
    
    evens = list(filter(lambda x: x % 2 == 0, numbers))
    print(f"Even numbers: {evens}")
    
    # Lambda with sorting
    people = [
        {"name": "Alice", "age": 25},
        {"name": "Bob", "age": 30},
        {"name": "Charlie", "age": 20}
    ]
    sorted_people = sorted(people, key=lambda p: p["age"])
    print(f"Sorted by age: {[p['name'] for p in sorted_people]}")

# Function annotations
def annotated_function(name: str, age: int) -> str:
    """Function with type annotations."""
    return f"{name} is {age} years old"

# Generator function
def number_generator(start, end):
    """Generate numbers in range."""
    for num in range(start, end + 1):
        yield num

# Recursive function
def factorial(n: int) -> int:
    """Recursive factorial function."""
    if n <= 1:
        return 1
    return n * factorial(n - 1)

# Memoization decorator
def memoize(func):
    """Decorator to cache function results."""
    cache = {}
    
    def wrapper(*args):
        if args in cache:
            return cache[args]
        result = func(*args)
        cache[args] = result
        return result
    return wrapper

# Real-world example: Data processing pipeline
class DataProcessor:
    """Data processing using functional concepts."""
    
    def __init__(self):
        self.data = []
    
    def add_data(self, *values):
        """Add data points."""
        self.data.extend(values)
    
    def filter_data(self, predicate):
        """Filter data using predicate function."""
        return list(filter(predicate, self.data))
    
    def transform_data(self, transformer):
        """Transform data using transformer function."""
        return list(map(transformer, self.data))
    
    def aggregate_data(self, aggregator, initial=0):
        """Aggregate data using aggregator function."""
        from functools import reduce
        return reduce(aggregator, self.data, initial)
    
    def sort_data(self, key_func):
        """Sort data using key function."""
        return sorted(self.data, key=key_func)
    
    def process_pipeline(self, *operations):
        """Process data through a pipeline of operations."""
        result = self.data
        for operation in operations:
            result = operation(result)
        return result

# Real-world example: Event system
class EventSystem:
    """Event system using closures and callbacks."""
    
    def __init__(self):
        self.listeners = {}
    
    def subscribe(self, event_name, callback):
        """Subscribe to an event with callback."""
        if event_name not in self.listeners:
            self.listeners[event_name] = []
        self.listeners[event_name].append(callback)
        print(f"Subscribed to {event_name}")
    
    def unsubscribe(self, event_name, callback):
        """Unsubscribe from an event."""
        if event_name in self.listeners:
            try:
                self.listeners[event_name].remove(callback)
                print(f"Unsubscribed from {event_name}")
            except ValueError:
                print(f"Callback not found for {event_name}")
    
    def emit(self, event_name, *args):
        """Emit an event to all listeners."""
        if event_name in self.listeners:
            for callback in self.listeners[event_name]:
                callback(*args)
            print(f"Emitted {event_name} to {len(self.listeners[event_name])} listeners")
        else:
            print(f"No listeners for {event_name}")
    
    def create_event_handler(self, event_name):
        """Create a specialized event handler."""
        def handler(*args):
            print(f"Handling {event_name} with args: {args}")
        return handler

# Real-world example: Configuration manager
class ConfigManager:
    """Configuration manager with function-based validation."""
    
    def __init__(self):
        self.config = {}
        self.validators = {}
    
    def add_validator(self, key, validator_func):
        """Add a validator function for a config key."""
        self.validators[key] = validator_func
        print(f"Added validator for {key}")
    
    def set_config(self, key, value):
        """Set configuration value with validation."""
        if key in self.validators:
            if not self.validators[key](value):
                print(f"Invalid value for {key}: {value}")
                return False
        
        self.config[key] = value
        print(f"Set {key} = {value}")
        return True
    
    def get_config(self, key, default=None):
        """Get configuration value."""
        return self.config.get(key, default)
    
    def get_config_section(self, prefix):
        """Get all config values with a prefix."""
        return {
            key[len(prefix):]: value
            for key, value in self.config.items()
            if key.startswith(prefix)
        }
    
    def validate_all(self):
        """Validate all configuration values."""
        errors = []
        for key, validator in self.validators.items():
            if key in self.config:
                if not validator(self.config[key]):
                    errors.append(f"Invalid {key}")
        return errors

# Real-world example: Function composition
class FunctionComposer:
    """Utility for function composition."""
    
    @staticmethod
    def compose(f, g):
        """Compose two functions: f(g(x))."""
        return lambda x: f(g(x))
    
    @staticmethod
    def pipe(*functions):
        """Create a pipeline of functions."""
        def pipeline(x):
            result = x
            for func in functions:
                result = func(result)
            return result
        return pipeline
    
    @staticmethod
    def curry(func):
        """Create curried version of a function."""
        def curried(*args):
            if len(args) >= func.__code__.co_argcount:
                return func(*args)
            return lambda *more_args: curried(*(args + more_args))
        return curried

# Real-world example: Lazy evaluation
class LazyEvaluator:
    """Lazy evaluation using generators and closures."""
    
    def __init__(self, data_source):
        self.data_source = data_source
        self._cache = None
    
    def get_data(self):
        """Get data lazily."""
        if self._cache is None:
            print("Computing data...")
            self._cache = self.data_source()
        else:
            print("Using cached data...")
        return self._cache
    
    def reset(self):
        """Reset cache."""
        self._cache = None
        print("Cache reset")

# Real-world example: Function registry
class FunctionRegistry:
    """Registry for functions with metadata."""
    
    def __init__(self):
        self.functions = {}
    
    def register(self, name, func, description="", category="general"):
        """Register a function with metadata."""
        self.functions[name] = {
            'func': func,
            'description': description,
            'category': category
        }
        print(f"Registered function: {name}")
    
    def get_function(self, name):
        """Get registered function."""
        if name in self.functions:
            return self.functions[name]['func']
        return None
    
    def get_info(self, name):
        """Get function information."""
        if name in self.functions:
            info = self.functions[name]
            return {
                'name': name,
                'description': info['description'],
                'category': info['category']
            }
        return None
    
    def list_by_category(self, category):
        """List functions by category."""
        return [
            name for name, info in self.functions.items()
            if info['category'] == category
        ]
    
    def execute(self, name, *args, **kwargs):
        """Execute a registered function."""
        func = self.get_function(name)
        if func:
            print(f"Executing {name}...")
            return func(*args, **kwargs)
        else:
            print(f"Function {name} not found")
            return None

if __name__ == "__main__":
    # Test closures
    print("=== Closures ===")
    add_five = outer_function(5)
    result = add_five(3)
    print(f"add_five(3) = {result}")
    
    # Test function factory
    print("\n=== Function Factory ===")
    double = create_multiplier(2)
    triple = create_multiplier(3)
    print(f"double(10) = {double(10)}")
    print(f"triple(10) = {triple(10)}")
    
    # Test higher-order function
    print("\n=== Higher-Order Function ===")
    def multiply(x, y):
        return x * y
    
    result = apply_operation(multiply, 4, 5)
    print(f"apply_operation(multiply, 4, 5) = {result}")
    
    # Test lambda examples
    lambda_examples()
    
    # Test function annotations
    print("\n=== Function Annotations ===")
    result = annotated_function("Alice", 25)
    print(f"annotated_function('Alice', 25) = {result}")
    
    # Test generator
    print("\n=== Generator Function ===")
    print("Numbers 1-5:")
    for num in number_generator(1, 5):
        print(f"  {num}")
    
    # Test recursion
    print("\n=== Recursive Function ===")
    print(f"factorial(5) = {factorial(5)}")
    
    # Test memoization
    print("\n=== Memoization ===")
    @memoize
    def fibonacci(n):
        if n <= 1:
            return n
        return fibonacci(n - 1) + fibonacci(n - 2)
    
    print(f"fibonacci(10) = {fibonacci(10)}")
    
    # Real-world examples
    print("\n=== Real-World Examples ===")
    
    # Data processor
    print("\n--- Data Processor ---")
    processor = DataProcessor()
    processor.add_data(1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
    
    # Filter even numbers
    evens = processor.filter_data(lambda x: x % 2 == 0)
    print(f"Even numbers: {evens}")
    
    # Transform to squares
    squares = processor.transform_data(lambda x: x ** 2)
    print(f"Squares: {squares}")
    
    # Aggregate sum
    total = processor.aggregate_data(lambda x, y: x + y)
    print(f"Sum: {total}")
    
    # Sort in reverse
    sorted_desc = processor.sort_data(lambda x: -x)
    print(f"Sorted descending: {sorted_desc}")
    
    # Pipeline: filter evens, then square, then sum
    pipeline_result = processor.process_pipeline(
        lambda data: list(filter(lambda x: x % 2 == 0, data)),
        lambda data: list(map(lambda x: x ** 2, data)),
        sum
    )
    print(f"Pipeline result (sum of squares of evens): {pipeline_result}")
    
    # Event system
    print("\n--- Event System ---")
    event_system = EventSystem()
    
    # Create event handlers
    user_handler = event_system.create_event_handler("user_login")
    data_handler = event_system.create_event_handler("data_update")
    
    # Subscribe to events
    event_system.subscribe("user_login", user_handler)
    event_system.subscribe("data_update", data_handler)
    
    # Emit events
    event_system.emit("user_login", "Alice")
    event_system.emit("data_update", {"action": "add", "item": "test"})
    
    # Configuration manager
    print("\n--- Configuration Manager ---")
    config = ConfigManager()
    
    # Add validators
    config.add_validator("port", lambda x: isinstance(x, int) and 1 <= x <= 65535)
    config.add_validator("email", lambda x: "@" in x and "." in x.split("@")[1])
    config.add_validator("debug", lambda x: isinstance(x, bool))
    
    # Set configuration
    config.set_config("port", 8080)
    config.set_config("email", "user@example.com")
    config.set_config("debug", True)
    config.set_config("port", 70000)  # Invalid
    
    # Get configuration
    print(f"Port: {config.get_config('port')}")
    print(f"Email: {config.get_config('email')}")
    print(f"Debug: {config.get_config('debug')}")
    
    # Function composition
    print("\n--- Function Composition ---")
    composer = FunctionComposer()
    
    def add_one(x):
        return x + 1
    
    def multiply_two(x):
        return x * 2
    
    # Compose functions
    add_then_multiply = composer.compose(multiply_two, add_one)
    result1 = add_then_multiply(5)  # (5 + 1) * 2 = 12
    print(f"add_then_multiply(5) = {result1}")
    
    # Create pipeline
    pipeline = composer.pipe(add_one, multiply_two, add_one)
    result2 = pipeline(5)  # ((5 + 1) * 2) + 1 = 13
    print(f"pipeline(5) = {result2}")
    
    # Lazy evaluation
    print("\n--- Lazy Evaluation ---")
    def expensive_computation():
        print("Performing expensive computation...")
        import time
        time.sleep(0.1)  # Simulate work
        return 42
    
    lazy = LazyEvaluator(expensive_computation)
    
    # First call - computes
    result1 = lazy.get_data()
    print(f"First call: {result1}")
    
    # Second call - uses cache
    result2 = lazy.get_data()
    print(f"Second call: {result2}")
    
    # Function registry
    print("\n--- Function Registry ---")
    registry = FunctionRegistry()
    
    # Register functions
    registry.register("add", lambda x, y: x + y, "Add two numbers", "math")
    registry.register("multiply", lambda x, y: x * y, "Multiply two numbers", "math")
    registry.register("greet", lambda name: f"Hello, {name}!", "Greet someone", "utility")
    
    # List by category
    math_functions = registry.list_by_category("math")
    print(f"Math functions: {math_functions}")
    
    # Execute functions
    sum_result = registry.execute("add", 10, 20)
    mult_result = registry.execute("multiply", 5, 6)
    greet_result = registry.execute("greet", "World")
    
    print(f"add(10, 20) = {sum_result}")
    print(f"multiply(5, 6) = {mult_result}")
    print(f"greet('World') = {greet_result}")
    
    # Get function info
    add_info = registry.get_info("add")
    print(f"Add function info: {add_info}")
