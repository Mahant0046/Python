"""
Functions Basics
===============

Fundamental concepts of functions in Python.
Functions are reusable blocks of code that perform specific tasks.
"""

# Basic function definition
def greet():
    """Simple function that prints a greeting."""
    print("Hello, World!")

# Function with parameters
def greet_person(name):
    """Function that takes a parameter."""
    print(f"Hello, {name}!")

# Function with multiple parameters
def greet_with_title(name, title):
    """Function with multiple parameters."""
    print(f"Hello, {title} {name}!")

# Function with default parameter
def greet_with_default(name="Guest"):
    """Function with default parameter."""
    print(f"Hello, {name}!")

# Function with return value
def add_numbers(a, b):
    """Function that returns a value."""
    return a + b

# Function with multiple return values
def get_name_parts(full_name):
    """Function that returns multiple values."""
    parts = full_name.split()
    if len(parts) >= 2:
        return parts[0], parts[-1]
    else:
        return full_name, ""

# Function with keyword arguments
def create_profile(name, age, city="Unknown"):
    """Function using keyword arguments."""
    return f"{name} is {age} years old and lives in {city}."

# Function with variable arguments
def sum_all(*numbers):
    """Function that accepts variable number of arguments."""
    return sum(numbers)

# Function with variable keyword arguments
def create_user_profile(**kwargs):
    """Function that accepts variable keyword arguments."""
    profile = {}
    for key, value in kwargs.items():
        profile[key] = value
    return profile

# Function with mixed arguments
def flexible_function(required, *args, **kwargs):
    """Function with required, positional, and keyword arguments."""
    result = f"Required: {required}"
    if args:
        result += f", Args: {args}"
    if kwargs:
        result += f", Kwargs: {kwargs}"
    return result

# Real-world example: Temperature converter
class TemperatureConverter:
    """Temperature conversion utility functions."""
    
    @staticmethod
    def celsius_to_fahrenheit(celsius):
        """Convert Celsius to Fahrenheit."""
        return (celsius * 9/5) + 32
    
    @staticmethod
    def fahrenheit_to_celsius(fahrenheit):
        """Convert Fahrenheit to Celsius."""
        return (fahrenheit - 32) * 5/9
    
    @staticmethod
    def celsius_to_kelvin(celsius):
        """Convert Celsius to Kelvin."""
        return celsius + 273.15
    
    @staticmethod
    def kelvin_to_celsius(kelvin):
        """Convert Kelvin to Celsius."""
        return kelvin - 273.15

# Real-world example: String utilities
class StringUtils:
    """String manipulation utility functions."""
    
    @staticmethod
    def is_palindrome(text):
        """Check if text is a palindrome."""
        # Remove non-alphanumeric characters and convert to lowercase
        cleaned = ''.join(char.lower() for char in text if char.isalnum())
        return cleaned == cleaned[::-1]
    
    @staticmethod
    def count_vowels(text):
        """Count vowels in text."""
        vowels = "aeiouAEIOU"
        return sum(1 for char in text if char in vowels)
    
    @staticmethod
    def reverse_words(text):
        """Reverse words in a sentence."""
        words = text.split()
        return ' '.join(words[::-1])
    
    @staticmethod
    def capitalize_words(text):
        """Capitalize first letter of each word."""
        return ' '.join(word.capitalize() for word in text.split())

# Real-world example: Math utilities
class MathUtils:
    """Mathematical utility functions."""
    
    @staticmethod
    def is_prime(n):
        """Check if a number is prime."""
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
    
    @staticmethod
    def factorial(n):
        """Calculate factorial of a number."""
        if n < 0:
            raise ValueError("Factorial is not defined for negative numbers")
        if n == 0 or n == 1:
            return 1
        
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result
    
    @staticmethod
    def gcd(a, b):
        """Calculate greatest common divisor."""
        while b:
            a, b = b, a % b
        return a
    
    @staticmethod
    def lcm(a, b):
        """Calculate least common multiple."""
        return abs(a * b) // MathUtils.gcd(a, b)

# Real-world example: File utilities
class FileUtils:
    """File operation utility functions."""
    
    @staticmethod
    def get_file_size(filename):
        """Get file size in different units."""
        import os
        
        if not os.path.exists(filename):
            return None
        
        size_bytes = os.path.getsize(filename)
        
        if size_bytes < 1024:
            return f"{size_bytes} B"
        elif size_bytes < 1024 * 1024:
            return f"{size_bytes / 1024:.1f} KB"
        elif size_bytes < 1024 * 1024 * 1024:
            return f"{size_bytes / (1024 * 1024):.1f} MB"
        else:
            return f"{size_bytes / (1024 * 1024 * 1024):.1f} GB"
    
    @staticmethod
    def get_file_extension(filename):
        """Get file extension from filename."""
        parts = filename.split('.')
        return parts[-1] if len(parts) > 1 else ""
    
    @staticmethod
    def is_image_file(filename):
        """Check if file is an image."""
        image_extensions = {'jpg', 'jpeg', 'png', 'gif', 'bmp', 'webp'}
        extension = FileUtils.get_file_extension(filename).lower()
        return extension in image_extensions

# Real-world example: Date utilities
class DateUtils:
    """Date and time utility functions."""
    
    @staticmethod
    def is_leap_year(year):
        """Check if a year is a leap year."""
        if year % 4 != 0:
            return False
        elif year % 100 != 0:
            return True
        else:
            return year % 400 == 0
    
    @staticmethod
    def days_in_month(year, month):
        """Get number of days in a month."""
        if month in [4, 6, 9, 11]:
            return 30
        elif month == 2:
            return 29 if DateUtils.is_leap_year(year) else 28
        else:
            return 31
    
    @staticmethod
    def get_age(birth_year, birth_month, birth_day):
        """Calculate age from birth date."""
        from datetime import datetime
        
        today = datetime.now()
        birth_date = datetime(birth_year, birth_month, birth_day)
        
        age = today.year - birth_date.year
        
        # Adjust age if birthday hasn't occurred this year
        if (today.month, today.day) < (birth_date.month, birth_date.day):
            age -= 1
        
        return age
    
    @staticmethod
    def format_date(date_string):
        """Format date string in multiple ways."""
        from datetime import datetime
        
        try:
            date_obj = datetime.strptime(date_string, "%Y-%m-%d")
            
            formats = {
                "US": date_obj.strftime("%m/%d/%Y"),
                "European": date_obj.strftime("%d/%m/%Y"),
                "ISO": date_obj.strftime("%Y-%m-%d"),
                "Long": date_obj.strftime("%B %d, %Y"),
                "Short": date_obj.strftime("%b %d, %Y")
            }
            
            return formats
        except ValueError:
            return "Invalid date format"

# Real-world example: Validation utilities
class ValidationUtils:
    """Input validation utility functions."""
    
    @staticmethod
    def is_email(email):
        """Validate email format."""
        import re
        
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    @staticmethod
    def is_phone(phone):
        """Validate phone number format."""
        import re
        
        # Remove common formatting characters
        cleaned = re.sub(r'[\s\-\(\)]', '', phone)
        
        # Check if it's all digits and reasonable length
        return cleaned.isdigit() and 10 <= len(cleaned) <= 15
    
    @staticmethod
    def is_strong_password(password):
        """Validate password strength."""
        if len(password) < 8:
            return False
        
        has_upper = any(c.isupper() for c in password)
        has_lower = any(c.islower() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_special = any(not c.isalnum() for c in password)
        
        return has_upper and has_lower and has_digit and has_special
    
    @staticmethod
    def is_credit_card(card_number):
        """Validate credit card number using Luhn algorithm."""
        # Remove spaces and dashes
        digits = [int(d) for d in card_number.replace(' ', '').replace('-', '')]
        
        if len(digits) < 13 or len(digits) > 19:
            return False
        
        # Luhn algorithm
        total = 0
        for i, digit in enumerate(reversed(digits)):
            if i % 2 == 1:
                digit *= 2
                if digit > 9:
                    digit -= 9
            total += digit
        
        return total % 10 == 0

if __name__ == "__main__":
    # Test basic functions
    print("=== Basic Function Examples ===")
    greet()
    greet_person("Alice")
    greet_with_title("Smith", "Dr.")
    greet_with_default()
    greet_with_default("Bob")
    
    result = add_numbers(5, 3)
    print(f"5 + 3 = {result}")
    
    first, last = get_name_parts("John Doe")
    print(f"First: {first}, Last: {last}")
    
    profile = create_profile("Alice", 25, city="New York")
    print(f"Profile: {profile}")
    
    total = sum_all(1, 2, 3, 4, 5)
    print(f"Sum of 1,2,3,4,5 = {total}")
    
    user_data = create_user_profile(name="Alice", age=25, city="NYC", country="USA")
    print(f"User data: {user_data}")
    
    flexible_result = flexible_function("Required", "arg1", "arg2", key1="value1", key2="value2")
    print(f"Flexible result: {flexible_result}")
    
    # Test utility classes
    print("\n=== Utility Function Examples ===")
    
    # Temperature converter
    print("\n--- Temperature Converter ---")
    temp_c = 25
    temp_f = TemperatureConverter.celsius_to_fahrenheit(temp_c)
    print(f"{temp_c}°C = {temp_f:.1f}°F")
    
    # String utilities
    print("\n--- String Utilities ---")
    text = "A man a plan a canal Panama"
    print(f"Is '{text}' a palindrome? {StringUtils.is_palindrome(text)}")
    print(f"Vowels in 'hello': {StringUtils.count_vowels('hello')}")
    print(f"Reverse 'hello world': {StringUtils.reverse_words('hello world')}")
    print(f"Capitalize 'hello world': {StringUtils.capitalize_words('hello world')}")
    
    # Math utilities
    print("\n--- Math Utilities ---")
    print(f"Is 17 prime? {MathUtils.is_prime(17)}")
    print(f"Factorial of 5: {MathUtils.factorial(5)}")
    print(f"GCD of 12 and 18: {MathUtils.gcd(12, 18)}")
    print(f"LCM of 12 and 18: {MathUtils.lcm(12, 18)}")
    
    # File utilities
    print("\n--- File Utilities ---")
    print(f"File extension of 'document.pdf': {FileUtils.get_file_extension('document.pdf')}")
    print(f"Is 'photo.jpg' an image? {FileUtils.is_image_file('photo.jpg')}")
    
    # Date utilities
    print("\n--- Date Utilities ---")
    print(f"Is 2024 a leap year? {DateUtils.is_leap_year(2024)}")
    print(f"Days in February 2024: {DateUtils.days_in_month(2024, 2)}")
    print(f"Age for 1990-05-15: {DateUtils.get_age(1990, 5, 15)}")
    
    date_formats = DateUtils.format_date("2024-01-15")
    print(f"Date formats for '2024-01-15': {date_formats}")
    
    # Validation utilities
    print("\n--- Validation Utilities ---")
    email = "user@example.com"
    print(f"Is '{email}' valid? {ValidationUtils.is_email(email)}")
    
    phone = "555-123-4567"
    print(f"Is '{phone}' valid? {ValidationUtils.is_phone(phone)}")
    
    password = "StrongPass123!"
    print(f"Is 'StrongPass123!' strong? {ValidationUtils.is_strong_password(password)}")
    
    card = "4532 1234 5678 9012"
    print(f"Is '{card}' valid credit card? {ValidationUtils.is_credit_card(card)}")
