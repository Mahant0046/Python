"""
Advanced Metaclass Patterns
===========================

Sophisticated metaclass applications and design patterns.
Demonstrates advanced metaclass usage in real-world scenarios.
"""

import time
import inspect

# Abstract base class metaclass
class AbstractMeta(type):
    """Metaclass for creating abstract base classes."""
    
    def __new__(cls, name, bases, namespace):
        # Find abstract methods
        abstract_methods = []
        
        for key, value in namespace.items():
            if (callable(value) and 
                getattr(value, '__is_abstract__', False)):
                abstract_methods.append(key)
        
        # Store abstract methods
        namespace['_abstract_methods'] = abstract_methods
        
        new_class = super().__new__(cls, name, bases, namespace)
        
        # Check if subclass implements all abstract methods
        if bases and any(hasattr(base, '_abstract_methods') for base in bases):
            for base in bases:
                if hasattr(base, '_abstract_methods'):
                    for method in base._abstract_methods:
                        if method not in namespace:
                            raise TypeError(
                                f"Class {name} must implement abstract method {method}"
                            )
        
        return new_class

# Decorator to mark methods as abstract
def abstractmethod(func):
    """Mark method as abstract."""
    func.__is_abstract__ = True
    return func

# Abstract base class using AbstractMeta
class DataProcessor(metaclass=AbstractMeta):
    """Abstract data processor."""
    
    @abstractmethod
    def load_data(self, source):
        """Load data from source."""
        pass
    
    @abstractmethod
    def process_data(self, data):
        """Process the data."""
        pass
    
    @abstractmethod
    def save_data(self, data, destination):
        """Save processed data."""
        pass

# Concrete implementation
class CSVProcessor(DataProcessor):
    """CSV data processor implementation."""
    
    def load_data(self, source):
        print(f"Loading CSV data from {source}")
        return ["data1", "data2", "data3"]
    
    def process_data(self, data):
        print("Processing CSV data")
        return [item.upper() for item in data]
    
    def save_data(self, data, destination):
        print(f"Saving processed data to {destination}")

# Metaclass for automatic interface implementation
class InterfaceMeta(type):
    """Metaclass that implements interface methods."""
    
    def __new__(cls, name, bases, namespace):
        # Add interface methods if not present
        if 'interface_methods' in namespace:
            for method_name, method_impl in namespace['interface_methods'].items():
                if method_name not in namespace:
                    namespace[method_name] = method_impl
        
        return super().__new__(cls, name, bases, namespace)

# Interface definition
class DatabaseInterface(metaclass=InterfaceMeta):
    """Database interface with automatic method implementation."""
    
    interface_methods = {
        'connect': lambda self: print("Connecting to database..."),
        'disconnect': lambda self: print("Disconnecting from database..."),
        'execute': lambda self, query: print(f"Executing: {query}")
    }

# Class using interface
class SQLiteDatabase(DatabaseInterface):
    """SQL database implementation."""
    
    def connect(self):
        print("Connecting to SQLite database...")
    
    def disconnect(self):
        print("Disconnecting from SQLite database...")

# Metaclass for dependency injection
class DependencyInjectionMeta(type):
    """Metaclass that handles dependency injection."""
    
    def __new__(cls, name, bases, namespace):
        # Create dependency container
        dependencies = {}
        
        # Find dependencies in namespace
        for key, value in namespace.items():
            if hasattr(value, '__dependency__'):
                dependencies[key] = value.__dependency__
        
        # Store dependencies and create init wrapper
        namespace['_dependencies'] = dependencies
        
        original_init = namespace.get('__init__')
        
        def new_init(self, *args, **kwargs):
            # Inject dependencies
            for dep_name, dep_type in dependencies.items():
                if dep_name in kwargs:
                    setattr(self, f'_{dep_name}', kwargs[dep_name])
                else:
                    # Create default instance
                    setattr(self, f'_{dep_name}', dep_type())
            
            if original_init:
                original_init(self, *args, **kwargs)
        
        namespace['__init__'] = new_init
        
        return super().__new__(cls, name, bases, namespace)

# Dependency decorator
def dependency(dep_type):
    """Mark method as dependency."""
    def decorator(func):
        func.__dependency__ = dep_type
        return func
    return decorator

# Service with dependency injection
class Logger:
    """Simple logger service."""
    
    def log(self, message):
        print(f"[LOG] {message}")

class Database:
    """Simple database service."""
    
    def query(self, sql):
        return f"Results for: {sql}"

class UserService(metaclass=DependencyInjectionMeta):
    """User service with dependency injection."""
    
    @dependency(Logger)
    def logger
        pass
    
    @dependency(Database)
    def database
        pass
    
    def create_user(self, username):
        self._logger.log(f"Creating user: {username}")
        result = self._database.query(f"INSERT INTO users VALUES ('{username}')")
        return result

# Metaclass for event handling
class EventMeta(type):
    """Metaclass that adds event handling capabilities."""
    
    def __new__(cls, name, bases, namespace):
        # Create event registry
        namespace['_events'] = {}
        
        # Wrap methods to emit events
        for key, value in namespace.items():
            if callable(value) and not key.startswith('_'):
                def make_event_wrapper(func):
                    def wrapper(self, *args, **kwargs):
                        # Emit before event
                        self.emit(f'before_{func.__name__}', *args, **kwargs)
                        
                        # Call original method
                        result = func(self, *args, **kwargs)
                        
                        # Emit after event
                        self.emit(f'after_{func.__name__}', result)
                        
                        return result
                    return wrapper
                
                namespace[key] = make_event_wrapper(value)
        
        return super().__new__(cls, name, bases, namespace)

# Mixin for event handling
class EventMixin:
    """Mixin class for event handling."""
    
    def on(self, event_name, callback):
        """Register event listener."""
        if event_name not in self._events:
            self._events[event_name] = []
        self._events[event_name].append(callback)
    
    def emit(self, event_name, *args, **kwargs):
        """Emit event to all listeners."""
        if event_name in self._events:
            for callback in self._events[event_name]:
                callback(*args, **kwargs)
    
    def off(self, event_name, callback):
        """Remove event listener."""
        if event_name in self._events:
            self._events[event_name].remove(callback)

# Class with event handling
class UserAccount(EventMixin, metaclass=EventMeta):
    """User account with event handling."""
    
    def __init__(self, username):
        self.username = username
        self.balance = 0
    
    def deposit(self, amount):
        """Deposit money with events."""
        self.balance += amount
        return self.balance
    
    def withdraw(self, amount):
        """Withdraw money with events."""
        if amount <= self.balance:
            self.balance -= amount
            return self.balance
        else:
            raise ValueError("Insufficient funds")

# Metaclass for caching
class CacheMeta(type):
    """Metaclass that adds caching capabilities."""
    
    def __new__(cls, name, bases, namespace):
        # Create cache storage
        namespace['_cache'] = {}
        namespace['_cache_enabled'] = True
        
        # Wrap methods with caching
        for key, value in namespace.items():
            if (callable(value) and 
                not key.startswith('_') and
                getattr(value, '__cacheable__', True)):
                
                def make_cached_wrapper(func):
                    def wrapper(self, *args, **kwargs):
                        if not self._cache_enabled:
                            return func(self, *args, **kwargs)
                        
                        # Create cache key
                        cache_key = str(args) + str(sorted(kwargs.items()))
                        
                        # Check cache
                        if cache_key in self._cache:
                            print(f"Cache hit for {func.__name__}")
                            return self._cache[cache_key]
                        
                        # Cache miss - compute and store
                        print(f"Cache miss for {func.__name__}")
                        result = func(self, *args, **kwargs)
                        self._cache[cache_key] = result
                        return result
                    return wrapper
                
                namespace[key] = make_cached_wrapper(value)
        
        return super().__new__(cls, name, bases, namespace)

# Decorator to control caching
def cacheable(enabled=True):
    """Control method caching."""
    def decorator(func):
        func.__cacheable__ = enabled
        return func
    return decorator

# Class with caching
class Calculator(metaclass=CacheMeta):
    """Calculator with method caching."""
    
    @cacheable()
    def fibonacci(self, n):
        """Calculate Fibonacci number with caching."""
        if n <= 1:
            return n
        return self.fibonacci(n-1) + self.fibonacci(n-2)
    
    @cacheable(False)  # Disable caching for this method
    def get_time(self):
        """Get current time (not cached)."""
        import time
        return time.time()
    
    def clear_cache(self):
        """Clear the cache."""
        self._cache.clear()
        print("Cache cleared")
    
    def enable_cache(self):
        """Enable caching."""
        self._cache_enabled = True
        print("Cache enabled")
    
    def disable_cache(self):
        """Disable caching."""
        self._cache_enabled = False
        print("Cache disabled")

# Demonstration functions
def abstract_demo():
    """Demonstrate abstract base class."""
    print("=== Abstract Base Class Demo ===")
    
    # This would fail at class definition
    try:
        class InvalidProcessor(DataProcessor):
            pass  # Missing abstract methods
    except TypeError as e:
        print(f"Error: {e}")
    
    # This should work
    processor = CSVProcessor()
    data = processor.load_data("data.csv")
    processed = processor.process_data(data)
    processor.save_data(processed, "output.csv")

def interface_demo():
    """Demonstrate interface implementation."""
    print("\n=== Interface Demo ===")
    
    db = SQLiteDatabase()
    db.connect()
    db.execute("SELECT * FROM users")
    db.disconnect()

def dependency_injection_demo():
    """Demonstrate dependency injection."""
    print("\n=== Dependency Injection Demo ===")
    
    # Create service with injected dependencies
    user_service = UserService()
    
    # Use service
    result = user_service.create_user("alice")
    print(f"Result: {result}")

def event_handling_demo():
    """Demonstrate event handling."""
    print("\n=== Event Handling Demo ===")
    
    account = UserAccount("alice")
    
    # Register event listeners
    def log_deposit(amount):
        print(f"Event: Deposit of ${amount} initiated")
    
    def log_withdrawal(amount):
        print(f"Event: Withdrawal of ${amount} initiated")
    
    def log_balance_change(new_balance):
        print(f"Event: Balance changed to ${new_balance}")
    
    account.on('before_deposit', log_deposit)
    account.on('before_withdraw', log_withdrawal)
    account.on('after_deposit', log_balance_change)
    account.on('after_withdraw', log_balance_change)
    
    # Trigger events
    account.deposit(100)
    account.withdraw(50)

def caching_demo():
    """Demonstrate method caching."""
    print("\n=== Caching Demo ===")
    
    calc = Calculator()
    
    # First call - cache miss
    result1 = calc.fibonacci(10)
    print(f"Fibonacci(10): {result1}")
    
    # Second call - cache hit
    result2 = calc.fibonacci(10)
    print(f"Fibonacci(10): {result2}")
    
    # Non-cached method
    time1 = calc.get_time()
    time.sleep(0.1)
    time2 = calc.get_time()
    print(f"Times: {time1}, {time2}")
    
    # Cache management
    calc.clear_cache()
    calc.disable_cache()
    result3 = calc.fibonacci(10)  # Should recompute
    print(f"Fibonacci(10) after cache clear: {result3}")

if __name__ == "__main__":
    abstract_demo()
    interface_demo()
    dependency_injection_demo()
    event_handling_demo()
    caching_demo()
