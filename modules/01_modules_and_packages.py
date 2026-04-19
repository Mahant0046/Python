"""
Modules and Packages
===================

Understanding Python modules and packages for code organization.
Modules allow you to organize code into reusable components.
"""

# Import statements
def import_examples():
    """Demonstrate different import methods."""
    print("=== Import Examples ===")
    
    # Import entire module
    import math
    print(f"Math pi: {math.pi}")
    print(f"Math sqrt(16): {math.sqrt(16)}")
    
    # Import specific functions
    from random import randint, choice
    random_num = randint(1, 10)
    random_choice = choice(["apple", "banana", "orange"])
    print(f"Random number: {random_num}")
    print(f"Random choice: {random_choice}")
    
    # Import with alias
    import numpy as np
    print(f"Numpy version: {np.__version__ if hasattr(np, '__version__') else 'imported'}")
    
    # Import all from module
    from datetime import datetime
    now = datetime.now()
    print(f"Current time: {now}")

# Creating modules
def create_custom_module():
    """Demonstrate creating and using custom modules."""
    print("\n=== Custom Module ===")
    
    # Create a simple module content
    module_content = '''
# Simple calculator module
def add(a, b):
    """Add two numbers."""
    return a + b

def subtract(a, b):
    """Subtract two numbers."""
    return a - b

def multiply(a, b):
    """Multiply two numbers."""
    return a * b

def divide(a, b):
    """Divide two numbers."""
    if b != 0:
        return a / b
    else:
        return "Cannot divide by zero"

class Calculator:
    """Calculator class."""
    
    def __init__(self):
        self.history = []
    
    def calculate(self, operation, a, b):
        """Perform calculation and store in history."""
        if operation == "add":
            result = a + b
        elif operation == "subtract":
            result = a - b
        elif operation == "multiply":
            result = a * b
        elif operation == "divide":
            result = a / b if b != 0 else "Cannot divide by zero"
        else:
            result = "Unknown operation"
        
        self.history.append({
            'operation': operation,
            'a': a,
            'b': b,
            'result': result
        })
        
        return result
    
    def get_history(self):
        """Get calculation history."""
        return self.history
'''
    
    # Write module to file
    with open("calculator.py", "w") as file:
        file.write(module_content)
    
    print("Created calculator.py module")
    
    # Import and use the module
    import calculator
    print(f"calculator.add(5, 3): {calculator.add(5, 3)}")
    print(f"calculator.multiply(4, 6): {calculator.multiply(4, 6)}")
    
    # Use the Calculator class
    calc = calculator.Calculator()
    result1 = calc.calculate("add", 10, 20)
    result2 = calc.calculate("multiply", 5, 6)
    
    print(f"Calculation 1: {result1}")
    print(f"Calculation 2: {result2}")
    print(f"History: {calc.get_history()}")

# Module attributes
def module_attributes():
    """Demonstrate module attributes."""
    print("\n=== Module Attributes ===")
    
    import math
    import sys
    
    # Module name
    print(f"math.__name__: {math.__name__}")
    
    # Module file
    print(f"math.__file__: {math.__file__}")
    
    # Module documentation
    print(f"math.__doc__: {math.__doc__[:50]}...")
    
    # Built-in modules
    print(f"sys.builtin_module_names: {sys.builtin_module_names[:5]}...")
    
    # Module search path
    print(f"sys.path (first 3): {sys.path[:3]}")

# Package structure
def create_package():
    """Demonstrate package creation."""
    print("\n=== Package Structure ===")
    
    import os
    
    # Create package directory structure
    package_dirs = [
        "my_package",
        "my_package/__init__.py",
        "my_package/utils.py",
        "my_package/models.py",
        "my_package/exceptions.py"
    ]
    
    # Create __init__.py
    init_content = '''
"""
My Package
===========

A sample Python package demonstrating package structure.
"""

__version__ = "1.0.0"
__author__ = "Python Developer"

from .utils import StringHelper, MathHelper
from .models import User, Product
from .exceptions import CustomError, ValidationError

__all__ = [
    "StringHelper", "MathHelper", 
    "User", "Product",
    "CustomError", "ValidationError"
]
'''
    
    # Create utils.py
    utils_content = '''
"""Utility functions for my package."""

class StringHelper:
    """Helper class for string operations."""
    
    @staticmethod
    def capitalize_words(text):
        """Capitalize first letter of each word."""
        return ' '.join(word.capitalize() for word in text.split())
    
    @staticmethod
    def is_palindrome(text):
        """Check if text is a palindrome."""
        cleaned = ''.join(c.lower() for c in text if c.isalnum())
        return cleaned == cleaned[::-1]

class MathHelper:
    """Helper class for math operations."""
    
    @staticmethod
    def factorial(n):
        """Calculate factorial."""
        if n < 0:
            raise ValueError("Factorial not defined for negative numbers")
        if n == 0 or n == 1:
            return 1
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result
    
    @staticmethod
    def is_prime(n):
        """Check if number is prime."""
        if n <= 1:
            return False
        if n <= 3:
            return True
        if n % 2 == 0 or n % 3 == 0:
            return False
        i = 5
        w = 2
        while i * i <= n:
            if n % i == 0:
                return False
            i += w
            w = 6 - w
        return True
'''
    
    # Create models.py
    models_content = '''
"""Data models for my package."""

class User:
    """User model class."""
    
    def __init__(self, username, email):
        self.username = username
        self.email = email
        self.created_at = self._get_timestamp()
    
    def __str__(self):
        return f"User({self.username}, {self.email})"
    
    def _get_timestamp(self):
        """Get current timestamp."""
        from datetime import datetime
        return datetime.now().isoformat()

class Product:
    """Product model class."""
    
    def __init__(self, product_id, name, price):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.in_stock = True
    
    def apply_discount(self, percentage):
        """Apply discount to price."""
        self.price *= (1 - percentage / 100)
    
    def __str__(self):
        return f"Product({self.name}, ${self.price:.2f})"
'''
    
    # Create exceptions.py
    exceptions_content = '''
"""Custom exceptions for my package."""

class CustomError(Exception):
    """Base custom exception."""
    pass

class ValidationError(CustomError):
    """Raised when validation fails."""
    pass

class DatabaseError(CustomError):
    """Raised when database operation fails."""
    pass
'''
    
    # Create package files
    files_to_create = [
        ("my_package/__init__.py", init_content),
        ("my_package/utils.py", utils_content),
        ("my_package/models.py", models_content),
        ("my_package/exceptions.py", exceptions_content)
    ]
    
    for file_path, content in files_to_create:
        # Create directory if it doesn't exist
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        
        with open(file_path, "w") as file:
            file.write(content)
        print(f"Created: {file_path}")
    
    print("\nPackage structure created successfully!")

# Using packages
def use_package():
    """Demonstrate using the created package."""
    print("\n=== Using Package ===")
    
    try:
        # Import from package
        from my_package import StringHelper, MathHelper, User, Product
        
        # Use StringHelper
        text = "hello world python"
        capitalized = StringHelper.capitalize_words(text)
        is_pal = StringHelper.is_palindrome("racecar")
        
        print(f"Original: {text}")
        print(f"Capitalized: {capitalized}")
        print(f"Is 'racecar' a palindrome? {is_pal}")
        
        # Use MathHelper
        fact = MathHelper.factorial(5)
        is_prime = MathHelper.is_prime(17)
        
        print(f"Factorial of 5: {fact}")
        print(f"Is 17 prime? {is_prime}")
        
        # Use models
        user = User("alice", "alice@example.com")
        product = Product("P001", "Laptop", 999.99)
        product.apply_discount(10)
        
        print(f"User: {user}")
        print(f"Product: {product}")
        
    except ImportError as e:
        print(f"Import error: {e}")
        print("Make sure the package is in the Python path")

# Real-world example: Plugin system
class PluginManager:
    """Simple plugin system using dynamic imports."""
    
    def __init__(self):
        self.plugins = {}
        self.plugin_dir = "plugins"
    
    def load_plugins(self):
        """Load all plugins from plugin directory."""
        import os
        import sys
        
        # Add plugin directory to path
        if self.plugin_dir not in sys.path:
            sys.path.insert(0, self.plugin_dir)
        
        if not os.path.exists(self.plugin_dir):
            os.makedirs(self.plugin_dir)
            print(f"Created plugin directory: {self.plugin_dir}")
            return
        
        # Load plugin files
        for filename in os.listdir(self.plugin_dir):
            if filename.endswith(".py") and not filename.startswith("__"):
                plugin_name = filename[:-3]  # Remove .py extension
                
                try:
                    # Dynamic import
                    plugin_module = __import__(plugin_name)
                    
                    # Check if plugin has required attributes
                    if hasattr(plugin_module, 'Plugin'):
                        plugin_class = getattr(plugin_module, 'Plugin')
                        plugin_instance = plugin_class()
                        self.plugins[plugin_name] = plugin_instance
                        print(f"Loaded plugin: {plugin_name}")
                    else:
                        print(f"Skipping {plugin_name}: No Plugin class found")
                        
                except Exception as e:
                    print(f"Error loading {plugin_name}: {e}")
    
    def execute_plugin(self, plugin_name, *args, **kwargs):
        """Execute a specific plugin."""
        if plugin_name in self.plugins:
            return self.plugins[plugin_name].execute(*args, **kwargs)
        else:
            return f"Plugin {plugin_name} not found"
    
    def list_plugins(self):
        """List all loaded plugins."""
        return list(self.plugins.keys())
    
    def get_plugin_info(self, plugin_name):
        """Get information about a plugin."""
        if plugin_name in self.plugins:
            plugin = self.plugins[plugin_name]
            return {
                'name': plugin_name,
                'version': getattr(plugin, 'version', 'unknown'),
                'description': getattr(plugin, 'description', 'No description')
            }
        return None

# Create sample plugins
def create_sample_plugins():
    """Create sample plugin files."""
    import os
    
    # Create plugins directory
    os.makedirs("plugins", exist_ok=True)
    
    # Plugin 1: Text processor
    text_plugin = '''
"""Text processing plugin."""

class Plugin:
    """Text processing plugin."""
    
    version = "1.0.0"
    description = "Provides text processing utilities"
    
    def execute(self, text, operation="upper"):
        """Execute text processing operation."""
        if operation == "upper":
            return text.upper()
        elif operation == "lower":
            return text.lower()
        elif operation == "reverse":
            return text[::-1]
        elif operation == "word_count":
            return len(text.split())
        else:
            return f"Unknown operation: {operation}"
'''
    
    # Plugin 2: Calculator
    calc_plugin = '''
"""Calculator plugin."""

class Plugin:
    """Calculator plugin."""
    
    version = "1.0.0"
    description = "Provides mathematical operations"
    
    def execute(self, a, b, operation="add"):
        """Execute mathematical operation."""
        if operation == "add":
            return a + b
        elif operation == "subtract":
            return a - b
        elif operation == "multiply":
            return a * b
        elif operation == "divide":
            return a / b if b != 0 else "Cannot divide by zero"
        else:
            return f"Unknown operation: {operation}"
'''
    
    # Write plugin files
    plugins = [
        ("plugins/text_processor.py", text_plugin),
        ("plugins/calculator.py", calc_plugin)
    ]
    
    for file_path, content in plugins:
        with open(file_path, "w") as file:
            file.write(content)
        print(f"Created plugin: {file_path}")

if __name__ == "__main__":
    # Run examples
    import_examples()
    create_custom_module()
    module_attributes()
    create_package()
    use_package()
    
    # Plugin system
    print("\n=== Plugin System ===")
    create_sample_plugins()
    
    plugin_manager = PluginManager()
    plugin_manager.load_plugins()
    
    print(f"Loaded plugins: {plugin_manager.list_plugins()}")
    
    # Execute plugins
    text_result = plugin_manager.execute_plugin("text_processor", "hello world", "upper")
    calc_result = plugin_manager.execute_plugin("calculator", 10, 5, "multiply")
    
    print(f"Text plugin result: {text_result}")
    print(f"Calculator plugin result: {calc_result}")
    
    # Get plugin info
    text_info = plugin_manager.get_plugin_info("text_processor")
    print(f"Text plugin info: {text_info}")
    
    # Clean up
    import os
    import shutil
    
    files_to_remove = [
        "calculator.py",
        "my_package",
        "plugins"
    ]
    
    for item in files_to_remove:
        if os.path.exists(item):
            if os.path.isfile(item):
                os.remove(item)
            elif os.path.isdir(item):
                shutil.rmtree(item)
            print(f"Cleaned up: {item}")
