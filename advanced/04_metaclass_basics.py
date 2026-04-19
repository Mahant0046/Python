"""
Metaclass Basics
================

Introduction to metaclasses and fundamental concepts.
Metaclasses are classes that create and control other classes.
"""

# Basic metaclass
class SingletonMeta(type):
    """Metaclass that implements singleton pattern."""
    
    def __init__(cls, name, bases, namespace):
        super().__init__(name, bases, namespace)
        cls._instance = None
    
    def __call__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__call__(*args, **kwargs)
        return cls._instance

# Class using singleton metaclass
class DatabaseConnection(metaclass=SingletonMeta):
    """Database connection using singleton pattern."""
    
    def __init__(self):
        self.connected = False
        self.connections = 0
    
    def connect(self):
        if not self.connected:
            self.connected = True
            print("Database connected!")
        else:
            print("Already connected to database!")
        self.connections += 1
    
    def disconnect(self):
        if self.connected:
            self.connected = False
            print("Database disconnected!")

# Metaclass that adds methods
class MethodInjectorMeta(type):
    """Metaclass that injects methods into classes."""
    
    def __new__(cls, name, bases, namespace):
        # Add common methods to all classes
        def get_class_info(self):
            return f"Class: {self.__class__.__name__}, Module: {self.__module__}"
        
        def get_methods(self):
            return [method for method in dir(self) if not method.startswith('_')]
        
        namespace['get_class_info'] = get_class_info
        namespace['get_methods'] = get_methods
        
        return super().__new__(cls, name, bases, namespace)

# Class using method injector metaclass
class UserService(metaclass=MethodInjectorMeta):
    """User service with injected methods."""
    
    def __init__(self):
        self.users = []
    
    def add_user(self, name):
        self.users.append(name)
        print(f"Added user: {name}")

# Metaclass for validation
class ValidationMeta(type):
    """Metaclass that validates class attributes."""
    
    def __new__(cls, name, bases, namespace):
        # Ensure all classes have required attributes
        if name != 'BaseModel':  # Skip base class
            required_attrs = ['table_name', 'primary_key']
            
            for attr in required_attrs:
                if attr not in namespace:
                    raise ValueError(f"Class {name} must define {attr}")
        
        return super().__new__(cls, name, bases, namespace)

# Base model using validation metaclass
class BaseModel(metaclass=ValidationMeta):
    """Base model with validation."""
    pass

class User(BaseModel):
    """User model with required attributes."""
    table_name = "users"
    primary_key = "id"

# Metaclass for property creation
class PropertyMeta(type):
    """Metaclass that automatically creates properties."""
    
    def __new__(cls, name, bases, namespace):
        # Convert _private attributes to properties
        for key, value in list(namespace.items()):
            if key.startswith('_') and not key.startswith('__'):
                property_name = key[1:]
                
                # Create getter
                def make_getter(attr):
                    def getter(self):
                        return getattr(self, attr)
                    return getter
                
                # Create setter
                def make_setter(attr):
                    def setter(self, value):
                        setattr(self, attr, value)
                    return setter
                
                # Create property
                prop = property(
                    make_getter(key),
                    make_setter(key)
                )
                namespace[property_name] = prop
        
        return super().__new__(cls, name, bases, namespace)

# Class using property metaclass
class Person(metaclass=PropertyMeta):
    """Person class with auto-generated properties."""
    
    def __init__(self):
        self._name = ""
        self._age = 0
        self._email = ""

# Metaclass for timing
class TimingMeta(type):
    """Metaclass that times method execution."""
    
    def __new__(cls, name, bases, namespace):
        import time
        
        # Wrap all methods with timing
        for key, value in namespace.items():
            if callable(value) and not key.startswith('_'):
                def make_timed(func):
                    def timed_method(self, *args, **kwargs):
                        start = time.time()
                        result = func(self, *args, **kwargs)
                        end = time.time()
                        print(f"{func.__name__} took {end - start:.4f} seconds")
                        return result
                    return timed_method
                
                namespace[key] = make_timed(value)
        
        return super().__new__(cls, name, bases, namespace)

# Class using timing metaclass
class DataProcessor(metaclass=TimingMeta):
    """Data processor with timed methods."""
    
    def process_data(self, data):
        """Process data with timing."""
        import time
        time.sleep(0.1)  # Simulate processing
        return [x * 2 for x in data]
    
    def analyze_data(self, data):
        """Analyze data with timing."""
        import time
        time.sleep(0.05)  # Simulate analysis
        return sum(data) / len(data)

# Metaclass for registration
class RegistryMeta(type):
    """Metaclass that registers classes."""
    
    _registry = {}
    
    def __new__(cls, name, bases, namespace):
        new_class = super().__new__(cls, name, bases, namespace)
        
        # Register class if it's not the base class
        if name != 'Plugin':
            cls._registry[name] = new_class
            print(f"Registered plugin: {name}")
        
        return new_class
    
    @classmethod
    def get_plugins(cls):
        """Get all registered plugins."""
        return cls._registry
    
    @classmethod
    def get_plugin(cls, name):
        """Get specific plugin by name."""
        return cls._registry.get(name)

# Base plugin class
class Plugin(metaclass=RegistryMeta):
    """Base plugin class."""
    
    def execute(self):
        """Execute plugin logic."""
        raise NotImplementedError("Subclasses must implement execute()")

# Example plugins
class EmailPlugin(Plugin):
    """Email notification plugin."""
    
    def execute(self):
        print("Sending email notification...")

class LogPlugin(Plugin):
    """Logging plugin."""
    
    def execute(self):
        print("Writing to log file...")

class SMSPlugin(Plugin):
    """SMS notification plugin."""
    
    def execute(self):
        print("Sending SMS notification...")

# Demonstration functions
def singleton_demo():
    """Demonstrate singleton pattern."""
    print("=== Singleton Demo ===")
    
    # Create multiple instances
    db1 = DatabaseConnection()
    db2 = DatabaseConnection()
    
    # Both should be the same instance
    print(f"db1 is db2: {db1 is db2}")
    
    db1.connect()
    db2.connect()  # Should show already connected
    print(f"Connection count: {db1.connections}")

def method_injection_demo():
    """Demonstrate method injection."""
    print("\n=== Method Injection Demo ===")
    
    service = UserService()
    service.add_user("Alice")
    
    # Use injected methods
    print(f"Class info: {service.get_class_info()}")
    print(f"Available methods: {service.get_methods()}")

def validation_demo():
    """Demonstrate validation metaclass."""
    print("\n=== Validation Demo ===")
    
    # This should work
    user = User()
    print(f"User table: {user.table_name}")
    
    # This would fail at class definition
    try:
        class InvalidModel(BaseModel):
            pass  # Missing required attributes
    except ValueError as e:
        print(f"Validation error: {e}")

def property_demo():
    """Demonstrate property creation."""
    print("\n=== Property Demo ===")
    
    person = Person()
    
    # Use auto-generated properties
    person.name = "Alice"
    person.age = 25
    person.email = "alice@example.com"
    
    print(f"Name: {person.name}")
    print(f"Age: {person.age}")
    print(f"Email: {person.email}")

def timing_demo():
    """Demonstrate timing metaclass."""
    print("\n=== Timing Demo ===")
    
    processor = DataProcessor()
    data = [1, 2, 3, 4, 5]
    
    # Methods should be timed automatically
    processed = processor.process_data(data)
    average = processor.analyze_data(data)
    
    print(f"Processed: {processed}")
    print(f"Average: {average}")

def registry_demo():
    """Demonstrate plugin registry."""
    print("\n=== Registry Demo ===")
    
    # Get all registered plugins
    plugins = RegistryMeta.get_plugins()
    print(f"Registered plugins: {list(plugins.keys())}")
    
    # Execute specific plugin
    email_plugin = RegistryMeta.get_plugin("EmailPlugin")
    if email_plugin:
        instance = email_plugin()
        instance.execute()

if __name__ == "__main__":
    singleton_demo()
    method_injection_demo()
    validation_demo()
    property_demo()
    timing_demo()
    registry_demo()
