"""
Context Managers and Error Handling
==================================

Context managers provide automatic resource management and cleanup.
This module covers 'with' statements and custom context managers.
"""

# Using built-in context managers
def file_operations():
    """Demonstrate file operations with context managers."""
    
    # Writing to file
    try:
        with open('test.txt', 'w') as file:
            file.write('Hello, World!\n')
            file.write('This is a test file.\n')
        print("File written successfully!")
    except IOError as e:
        print(f"Error writing file: {e}")
    
    # Reading from file
    try:
        with open('test.txt', 'r') as file:
            content = file.read()
            print("File content:")
            print(content)
    except FileNotFoundError:
        print("File not found!")
    except IOError as e:
        print(f"Error reading file: {e}")

# Custom context manager using class
class Timer:
    """Context manager for timing operations."""
    
    def __init__(self, description="Operation"):
        self.description = description
        self.start_time = None
        self.end_time = None
    
    def __enter__(self):
        import time
        self.start_time = time.time()
        print(f"Starting {self.description}...")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        import time
        self.end_time = time.time()
        elapsed = self.end_time - self.start_time
        
        if exc_type is None:
            print(f"{self.description} completed in {elapsed:.4f} seconds")
        else:
            print(f"{self.description} failed after {elapsed:.4f} seconds")
            print(f"Error: {exc_val}")
        
        # Return False to propagate exceptions, True to suppress them
        return False

# Context manager for database connections
class DatabaseConnection:
    """Context manager for database connections."""
    
    def __init__(self, connection_string):
        self.connection_string = connection_string
        self.connection = None
    
    def __enter__(self):
        print(f"Connecting to database: {self.connection_string}")
        # Simulate connection
        self.connection = f"Connected to {self.connection_string}"
        return self.connection
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.connection:
            print("Closing database connection...")
            self.connection = None
        return False

# Context manager for temporary directory
import tempfile
import os

class TemporaryDirectory:
    """Context manager for temporary directory."""
    
    def __init__(self):
        self.temp_dir = None
    
    def __enter__(self):
        self.temp_dir = tempfile.mkdtemp()
        print(f"Created temporary directory: {self.temp_dir}")
        return self.temp_dir
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.temp_dir and os.path.exists(self.temp_dir):
            import shutil
            shutil.rmtree(self.temp_dir)
            print(f"Removed temporary directory: {self.temp_dir}")
        return False

# Context manager for logging
class Logger:
    """Context manager for logging operations."""
    
    def __init__(self, log_file="app.log"):
        self.log_file = log_file
        self.file_handle = None
    
    def __enter__(self):
        self.file_handle = open(self.log_file, 'a')
        return self
    
    def log(self, message):
        """Log message to file."""
        import datetime
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] {message}\n"
        self.file_handle.write(log_entry)
        self.file_handle.flush()
        print(f"Logged: {message}")
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.file_handle:
            self.file_handle.close()
        return False

# Context manager function using @contextmanager
from contextlib import contextmanager

@contextmanager
def safe_division():
    """Context manager for safe division operations."""
    print("Starting safe division context...")
    try:
        yield
        print("Safe division completed successfully!")
    except ZeroDivisionError:
        print("Division by zero caught in context!")
    except Exception as e:
        print(f"Unexpected error in context: {e}")
    finally:
        print("Safe division context ended.")

@contextmanager
def temporary_file(content=""):
    """Context manager for temporary file."""
    import tempfile
    import os
    
    temp_file = tempfile.NamedTemporaryFile(mode='w', delete=False)
    try:
        temp_file.write(content)
        temp_file.close()
        yield temp_file.name
    finally:
        if os.path.exists(temp_file.name):
            os.unlink(temp_file.name)
            print(f"Temporary file {temp_file.name} removed")

# Real-world example: Configuration manager
class ConfigurationManager:
    """Context manager for configuration loading."""
    
    def __init__(self, config_file):
        self.config_file = config_file
        self.config = None
    
    def __enter__(self):
        import json
        
        try:
            with open(self.config_file, 'r') as file:
                self.config = json.load(file)
            print(f"Configuration loaded from {self.config_file}")
            return self.config
        except FileNotFoundError:
            print(f"Configuration file {self.config_file} not found!")
            return {}
        except json.JSONDecodeError:
            print(f"Invalid JSON in {self.config_file}!")
            return {}
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        # Save configuration if modified
        if self.config:
            import json
            try:
                with open(self.config_file, 'w') as file:
                    json.dump(self.config, file, indent=2)
                print(f"Configuration saved to {self.config_file}")
            except Exception as e:
                print(f"Error saving configuration: {e}")
        return False

# Real-world example: API request manager
class APIRequestManager:
    """Context manager for API requests."""
    
    def __init__(self, base_url, timeout=30):
        self.base_url = base_url
        self.timeout = timeout
        self.session = None
    
    def __enter__(self):
        import requests
        
        self.session = requests.Session()
        self.session.timeout = self.timeout
        print(f"API session created for {self.base_url}")
        return self.session
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            self.session.close()
            print("API session closed")
        return False

if __name__ == "__main__":
    print("=== Context Managers Demo ===")
    
    # Test file operations
    print("Testing file operations:")
    file_operations()
    
    # Test timer context manager
    print("\nTesting timer context manager:")
    with Timer("Data processing"):
        import time
        time.sleep(0.1)
    
    # Test database connection context manager
    print("\nTesting database connection:")
    with DatabaseConnection("localhost:5432") as conn:
        print(f"Using connection: {conn}")
    
    # Test temporary directory context manager
    print("\nTesting temporary directory:")
    with TemporaryDirectory() as temp_dir:
        print(f"Working in temporary directory: {temp_dir}")
        # Create a test file
        test_file = os.path.join(temp_dir, "test.txt")
        with open(test_file, 'w') as f:
            f.write("Test content")
        print(f"Created test file: {test_file}")
    
    # Test logger context manager
    print("\nTesting logger context manager:")
    with Logger("test.log") as logger:
        logger.log("Application started")
        logger.log("Processing data...")
        logger.log("Application completed")
    
    # Test contextmanager function
    print("\nTesting safe division context:")
    with safe_division():
        result = 10 / 2
        print(f"10 / 2 = {result}")
    
    with safe_division():
        result = 10 / 0
        print(f"This won't print: {result}")
    
    # Test temporary file context manager
    print("\nTesting temporary file:")
    with temporary_file("Hello, temporary file!") as temp_file:
        print(f"Temporary file: {temp_file}")
        with open(temp_file, 'r') as f:
            content = f.read()
            print(f"Content: {content}")
    
    # Test configuration manager
    print("\nTesting configuration manager:")
    with ConfigurationManager("test_config.json") as config:
        if config:
            config["app_name"] = "Test Application"
            config["version"] = "1.0.0"
            print(f"Configuration: {config}")
    
    # Clean up test files
    try:
        os.remove("test.txt")
        os.remove("test.log")
        os.remove("test_config.json")
        print("\nTest files cleaned up.")
    except:
        pass
