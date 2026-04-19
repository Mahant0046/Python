"""
Data Types Fundamentals
=======================

Fundamental Python data types: numbers, strings, and booleans.
Understanding these basics is essential for Python programming.
"""

# Integer operations
def integer_examples():
    """Demonstrate integer operations."""
    print("=== Integer Examples ===")
    
    # Basic operations
    a = 42
    b = 17
    
    print(f"a = {a}, b = {b}")
    print(f"a + b = {a + b}")
    print(f"a - b = {a - b}")
    print(f"a * b = {a * b}")
    print(f"a // b = {a // b}")  # Integer division
    print(f"a % b = {a % b}")    # Modulo
    print(f"a ** b = {a ** b}")    # Exponentiation
    
    # Type checking
    print(f"Type of a: {type(a)}")
    print(f"Is a integer? {isinstance(a, int)}")

# Float operations
def float_examples():
    """Demonstrate float operations."""
    print("\n=== Float Examples ===")
    
    # Basic operations
    x = 3.14
    y = 2.71
    
    print(f"x = {x}, y = {y}")
    print(f"x + y = {x + y}")
    print(f"x - y = {x - y}")
    print(f"x * y = {x * y}")
    print(f"x / y = {x / y}")
    
    # Special float values
    print(f"Square root of -1: {(-1) ** 0.5}")
    print(f"Division by zero: {1.0 / 0}")
    
    # Type checking
    print(f"Type of x: {type(x)}")
    print(f"Is x float? {isinstance(x, float)}")

# String operations
def string_examples():
    """Demonstrate string operations."""
    print("\n=== String Examples ===")
    
    # Basic string operations
    text = "Hello, World!"
    print(f"Original: {text}")
    print(f"Uppercase: {text.upper()}")
    print(f"Lowercase: {text.lower()}")
    print(f"Title case: {text.title()}")
    print(f"Length: {len(text)}")
    
    # String slicing
    print(f"First 5 chars: {text[:5]}")
    print(f"Last 5 chars: {text[-5:]}")
    print(f"Middle: {text[7:12]}")
    
    # String methods
    print(f"Contains 'World': {'World' in text}")
    print(f"Replace: {text.replace('World', 'Python')}")
    print(f"Split: {text.split(', ')}")
    
    # String formatting
    name = "Alice"
    age = 25
    formatted = f"{name} is {age} years old"
    print(f"Formatted: {formatted}")

# Boolean operations
def boolean_examples():
    """Demonstrate boolean operations."""
    print("\n=== Boolean Examples ===")
    
    # Boolean values
    is_true = True
    is_false = False
    
    print(f"is_true = {is_true}")
    print(f"is_false = {is_false}")
    print(f"not is_true = {not is_true}")
    print(f"is_true and is_false = {is_true and is_false}")
    print(f"is_true or is_false = {is_true or is_false}")
    
    # Truthiness
    print(f"bool(0) = {bool(0)}")
    print(f"bool(1) = {bool(1)}")
    print(f"bool('') = {bool('')}")
    print(f"bool('hello') = {bool('hello')}")
    print(f"bool([]) = {bool([])}")
    print(f"bool([1, 2, 3]) = {bool([1, 2, 3])}")

# Type conversion
def type_conversion_examples():
    """Demonstrate type conversion."""
    print("\n=== Type Conversion Examples ===")
    
    # String to number
    str_num = "42"
    int_num = int(str_num)
    float_num = float(str_num)
    
    print(f"String '{str_num}' to int: {int_num}")
    print(f"String '{str_num}' to float: {float_num}")
    
    # Number to string
    num = 3.14
    str_num = str(num)
    print(f"Number {num} to string: '{str_num}'")
    
    # Boolean conversion
    value = 0
    bool_val = bool(value)
    print(f"Value {value} to boolean: {bool_val}")
    
    # Safe conversion
    def safe_int_convert(value, default=0):
        """Safely convert to integer."""
        try:
            return int(value)
        except (ValueError, TypeError):
            return default
    
    print(f"Safe convert 'abc': {safe_int_convert('abc')}")
    print(f"Safe convert '123': {safe_int_convert('123')}")

# Real-world example: User profile
class UserProfile:
    """User profile with type validation."""
    
    def __init__(self, name, age, height, is_active):
        self.name = self._validate_string(name)
        self.age = self._validate_int(age)
        self.height = self._validate_float(height)
        self.is_active = self._validate_bool(is_active)
    
    def _validate_string(self, value):
        """Validate string input."""
        if not isinstance(value, str):
            raise ValueError("Name must be a string")
        if len(value.strip()) == 0:
            raise ValueError("Name cannot be empty")
        return value.strip()
    
    def _validate_int(self, value):
        """Validate integer input."""
        if not isinstance(value, int):
            if isinstance(value, str) and value.isdigit():
                return int(value)
            raise ValueError("Age must be an integer")
        if value < 0:
            raise ValueError("Age cannot be negative")
        return value
    
    def _validate_float(self, value):
        """Validate float input."""
        if not isinstance(value, (int, float)):
            if isinstance(value, str):
                try:
                    return float(value)
                except ValueError:
                    pass
            raise ValueError("Height must be a number")
        return float(value)
    
    def _validate_bool(self, value):
        """Validate boolean input."""
        if isinstance(value, bool):
            return value
        if isinstance(value, str):
            return value.lower() in ('true', 'yes', '1')
        if isinstance(value, int):
            return bool(value)
        raise ValueError("Active status must be boolean")
    
    def get_profile_info(self):
        """Get formatted profile information."""
        return f"Name: {self.name}, Age: {self.age}, Height: {self.height}m, Active: {self.is_active}"

# Real-world example: Calculator
class SimpleCalculator:
    """Simple calculator with type checking."""
    
    def add(self, a, b):
        """Add two numbers."""
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            raise TypeError("Both operands must be numbers")
        return a + b
    
    def subtract(self, a, b):
        """Subtract two numbers."""
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            raise TypeError("Both operands must be numbers")
        return a - b
    
    def multiply(self, a, b):
        """Multiply two numbers."""
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            raise TypeError("Both operands must be numbers")
        return a * b
    
    def divide(self, a, b):
        """Divide two numbers."""
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            raise TypeError("Both operands must be numbers")
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    
    def power(self, base, exponent):
        """Calculate base to the power of exponent."""
        if not isinstance(base, (int, float)) or not isinstance(exponent, (int, float)):
            raise TypeError("Both operands must be numbers")
        return base ** exponent

# Real-world example: Text processor
class TextProcessor:
    """Text processor with string operations."""
    
    def __init__(self, text):
        self.original_text = text
        self.processed_text = text
    
    def word_count(self):
        """Count words in text."""
        return len(self.processed_text.split())
    
    def character_count(self):
        """Count characters in text."""
        return len(self.processed_text)
    
    def remove_extra_spaces(self):
        """Remove extra whitespace."""
        self.processed_text = ' '.join(self.processed_text.split())
        return self.processed_text
    
    def capitalize_sentences(self):
        """Capitalize first letter of each sentence."""
        sentences = self.processed_text.split('. ')
        capitalized = [s.capitalize() for s in sentences if s]
        self.processed_text = '. '.join(capitalized)
        return self.processed_text
    
    def find_and_replace(self, find_text, replace_text):
        """Find and replace text."""
        self.processed_text = self.processed_text.replace(find_text, replace_text)
        return self.processed_text
    
    def get_statistics(self):
        """Get text statistics."""
        return {
            'original_length': len(self.original_text),
            'processed_length': len(self.processed_text),
            'word_count': self.word_count(),
            'character_count': self.character_count()
        }

if __name__ == "__main__":
    # Run all examples
    integer_examples()
    float_examples()
    string_examples()
    boolean_examples()
    type_conversion_examples()
    
    # Real-world examples
    print("\n=== Real-World Examples ===")
    
    # User profile
    try:
        profile = UserProfile("Alice Smith", "25", "1.65", "yes")
        print(f"Profile: {profile.get_profile_info()}")
    except ValueError as e:
        print(f"Profile error: {e}")
    
    # Calculator
    calc = SimpleCalculator()
    print(f"\nCalculator: 5 + 3 = {calc.add(5, 3)}")
    print(f"Calculator: 10 / 2 = {calc.divide(10, 2)}")
    
    # Text processor
    processor = TextProcessor("  hello world. this is a test.  ")
    processor.remove_extra_spaces()
    processor.capitalize_sentences()
    stats = processor.get_statistics()
    print(f"\nText stats: {stats}")
    print(f"Processed text: '{processor.processed_text}'")
