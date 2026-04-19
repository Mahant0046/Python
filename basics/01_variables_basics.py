"""
Python Variables Basics
====================

Variables are containers for storing data values. In Python, you don't need to 
declare variable types explicitly - Python automatically determines the type 
based on the assigned value.

This module covers basic variable creation and type checking.
"""

# Basic variable creation
name = "Alice"           # String
age = 25                 # Integer
height = 5.7             # Float
is_student = True         # Boolean
balance = 1000.50        # Float for money

print(f"Name: {name} (type: {type(name).__name__})")
print(f"Age: {age} (type: {type(age).__name__})")
print(f"Height: {height} (type: {type(height).__name__})")
print(f"Is Student: {is_student} (type: {type(is_student).__name__})")
print(f"Balance: ${balance} (type: {type(balance).__name__})")

# Type conversion examples
age_str = str(age)       # Convert to string
height_int = int(height)   # Convert to integer (truncates)
balance_str = f"${balance:.2f}"  # Format as currency

print(f"\nType conversions:")
print(f"Age as string: '{age_str}'")
print(f"Height as integer: {height_int}")
print(f"Balance formatted: {balance_str}")

# Variable naming rules and best practices
first_name = "John"      # Good: descriptive, snake_case
lastName = "Doe"        # Avoid: camelCase
user_age = 30           # Good: clear purpose
x = 42                  # Poor: not descriptive
temp = "temporary"       # Acceptable: common abbreviation

print(f"\nVariable naming examples:")
print(f"Good: first_name = {first_name}")
print(f"Avoid: lastName = {lastName}")
print(f"Good: user_age = {user_age}")

# Dynamic typing demonstration
dynamic_var = 42
print(f"\nDynamic typing:")
print(f"dynamic_var = {dynamic_var} (type: {type(dynamic_var).__name__})")

dynamic_var = "Hello World"
print(f"dynamic_var = {dynamic_var} (type: {type(dynamic_var).__name__})")

dynamic_var = [1, 2, 3]
print(f"dynamic_var = {dynamic_var} (type: {type(dynamic_var).__name__})")

# Real-world example: User profile
user_profile = {
    "username": "alice123",
    "full_name": "Alice Johnson",
    "email": "alice@example.com",
    "is_verified": True,
    "account_balance": 1250.75
}

print(f"\nReal-world example - User Profile:")
for key, value in user_profile.items():
    print(f"  {key}: {value} ({type(value).__name__})")
