"""
Try-Except Basics
=================

Fundamental exception handling using try-except blocks.
Essential for writing robust and error-resistant Python programs.
"""

# Basic try-except
def divide_numbers(a, b):
    """Safely divide two numbers."""
    try:
        result = a / b
        return result
    except ZeroDivisionError:
        print("Error: Cannot divide by zero!")
        return None
    except TypeError:
        print("Error: Both arguments must be numbers!")
        return None

# Multiple exception handling
def process_data(data):
    """Process data with multiple potential errors."""
    try:
        # Convert to number and perform calculation
        number = float(data)
        result = 100 / number
        return result
    except ValueError:
        print(f"Error: '{data}' is not a valid number!")
        return None
    except ZeroDivisionError:
        print("Error: Cannot divide by zero!")
        return None
    except Exception as e:
        print(f"Unexpected error: {e}")
        return None

# Using finally and else
def file_processor(filename):
    """Process file with proper cleanup."""
    try:
        with open(filename, 'r') as file:
            content = file.read()
            return content
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found!")
        return None
    except IOError:
        print(f"Error: Cannot read file '{filename}'!")
        return None
    else:
        print(f"File '{filename}' read successfully!")
    finally:
        print("File processing completed.")

# Raising exceptions
def validate_age(age):
    """Validate age and raise exception if invalid."""
    if not isinstance(age, (int, float)):
        raise TypeError("Age must be a number!")
    if age < 0:
        raise ValueError("Age cannot be negative!")
    if age > 150:
        raise ValueError("Age seems unrealistic!")
    return True

# Real-world example: Safe calculator
class SafeCalculator:
    """Calculator with comprehensive error handling."""
    
    def add(self, a, b):
        """Safe addition."""
        try:
            result = a + b
            return result
        except TypeError:
            print("Error: Both operands must be numbers!")
            return None
    
    def subtract(self, a, b):
        """Safe subtraction."""
        try:
            result = a - b
            return result
        except TypeError:
            print("Error: Both operands must be numbers!")
            return None
    
    def multiply(self, a, b):
        """Safe multiplication."""
        try:
            result = a * b
            return result
        except TypeError:
            print("Error: Both operands must be numbers!")
            return None
    
    def divide(self, a, b):
        """Safe division."""
        try:
            result = a / b
            return result
        except ZeroDivisionError:
            print("Error: Cannot divide by zero!")
            return None
        except TypeError:
            print("Error: Both operands must be numbers!")
            return None

# Real-world example: Database connection simulation
class DatabaseConnection:
    """Simulate database connection with error handling."""
    
    def __init__(self, connection_string):
        self.connection_string = connection_string
        self.connected = False
    
    def connect(self):
        """Connect to database."""
        try:
            if not self.connection_string:
                raise ValueError("Connection string cannot be empty!")
            
            # Simulate connection
            print(f"Connecting to database: {self.connection_string}")
            self.connected = True
            print("Connected successfully!")
            return True
        except ValueError as e:
            print(f"Connection error: {e}")
            return False
        except Exception as e:
            print(f"Unexpected connection error: {e}")
            return False
    
    def execute_query(self, query):
        """Execute SQL query."""
        try:
            if not self.connected:
                raise ConnectionError("Not connected to database!")
            
            if not query:
                raise ValueError("Query cannot be empty!")
            
            print(f"Executing query: {query}")
            return "Query executed successfully"
        except ConnectionError as e:
            print(f"Database error: {e}")
            return None
        except ValueError as e:
            print(f"Query error: {e}")
            return None
        except Exception as e:
            print(f"Unexpected query error: {e}")
            return None
    
    def disconnect(self):
        """Disconnect from database."""
        try:
            if self.connected:
                print("Disconnecting from database...")
                self.connected = False
                print("Disconnected successfully!")
            else:
                print("Already disconnected!")
        except Exception as e:
            print(f"Disconnection error: {e}")

# Real-world example: Configuration file reader
def read_config(filename):
    """Read configuration file with error handling."""
    import json
    
    try:
        with open(filename, 'r') as file:
            config = json.load(file)
            
            # Validate required fields
            required_fields = ['host', 'port', 'database']
            for field in required_fields:
                if field not in config:
                    raise ValueError(f"Missing required field: {field}")
            
            return config
    except FileNotFoundError:
        print(f"Error: Configuration file '{filename}' not found!")
        return None
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON in configuration file!")
        return None
    except ValueError as e:
        print(f"Configuration error: {e}")
        return None
    except Exception as e:
        print(f"Unexpected error reading configuration: {e}")
        return None

if __name__ == "__main__":
    print("=== Try-Except Basics Demo ===")
    
    # Test basic division
    print("Testing division:")
    result1 = divide_numbers(10, 2)
    print(f"10 / 2 = {result1}")
    
    result2 = divide_numbers(10, 0)
    print(f"10 / 0 = {result2}")
    
    result3 = divide_numbers("10", 2)
    print(f"'10' / 2 = {result3}")
    
    # Test data processing
    print("\nTesting data processing:")
    data_items = ["50", "abc", "0", "25"]
    for item in data_items:
        result = process_data(item)
        print(f"Processing '{item}': {result}")
    
    # Test file processing
    print("\nTesting file processing:")
    file_processor("nonexistent.txt")
    
    # Test age validation
    print("\nTesting age validation:")
    ages = [25, -5, 200, "thirty"]
    for age in ages:
        try:
            is_valid = validate_age(age)
            print(f"Age {age}: Valid")
        except Exception as e:
            print(f"Age {age}: {e}")
    
    # Test safe calculator
    print("\nTesting safe calculator:")
    calc = SafeCalculator()
    print(f"Addition: {calc.add(5, 3)}")
    print(f"Division: {calc.divide(10, 0)}")
    print(f"Type error: {calc.add(5, 'abc')}")
    
    # Test database connection
    print("\nTesting database connection:")
    db = DatabaseConnection("localhost:5432")
    db.connect()
    db.execute_query("SELECT * FROM users")
    db.disconnect()
    
    # Test configuration reading
    print("\nTesting configuration reading:")
    config = read_config("config.json")
    print(f"Configuration: {config}")
