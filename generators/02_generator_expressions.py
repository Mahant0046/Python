"""
Generator Expressions
======================

Generator expressions provide a concise way to create generators.
They are similar to list comprehensions but use parentheses instead of brackets.
"""

def generator_expression_examples():
    """Demonstrate various generator expression patterns."""
    
    # Basic generator expression
    numbers = range(1, 11)
    squares = (x * x for x in numbers)
    
    print("Squares using generator expression:")
    for square in squares:
        print(f"  {square}")
    
    # Generator expression with condition
    even_squares = (x * x for x in numbers if x % 2 == 0)
    
    print("\nEven squares:")
    for even_square in even_squares:
        print(f"  {even_square}")
    
    # Generator expression with transformation
    words = ["hello", "world", "python", "generator"]
    uppercase_lengths = ((word.upper(), len(word)) for word in words)
    
    print("\nUppercase words and their lengths:")
    for word, length in uppercase_lengths:
        print(f"  {word}: {length}")
    
    # Nested generator expressions
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    flattened = (item for row in matrix for item in row)
    
    print("\nFlattened matrix:")
    for item in flattened:
        print(f"  {item}")

# Real-world example: Processing large datasets
def process_large_dataset():
    """Process large dataset using generator expressions."""
    import random
    
    # Simulate large dataset
    data = (random.randint(1, 1000) for _ in range(1000000))
    
    # Filter and transform using generator expressions
    filtered_data = (x for x in data if x % 2 == 0)
    processed_data = (x * 2 for x in filtered_data)
    
    # Take first 10 results
    print("First 10 processed even numbers (multiplied by 2):")
    for i, result in enumerate(processed_data):
        print(f"  {result}")
        if i >= 9:  # Stop after 10 results
            break

# Real-world example: Text processing pipeline
def text_processing_pipeline():
    """Process text using generator expressions."""
    text = "This is a sample text for demonstrating generator expressions in Python"
    
    # Create processing pipeline
    words = (word.strip('.,!?') for word in text.split())
    filtered = (word for word in words if len(word) > 3)
    uppercase = (word.upper() for word in filtered)
    
    print("Text processing pipeline:")
    for word in uppercase:
        print(f"  {word}")

# Real-world example: File processing
def process_files():
    """Process multiple files using generator expressions."""
    import os
    
    # Get all Python files in current directory
    python_files = (f for f in os.listdir('.') if f.endswith('.py'))
    
    # Count lines in each file
    line_counts = ((f, sum(1 for _ in open(f, 'r'))) for f in python_files)
    
    print("Line counts for Python files:")
    for filename, count in line_counts:
        print(f"  {filename}: {count} lines")

# Real-world example: Data validation
def validate_data():
    """Validate data using generator expressions."""
    import random
    
    # Generate sample data
    data = (random.randint(1, 100) for _ in range(100))
    
    # Validation pipeline
    positive = (x for x in data if x > 0)
    in_range = (x for x in positive if 10 <= x <= 90)
    valid = (x for x in in_range if x % 5 == 0)
    
    print("Valid numbers (positive, 10-90, divisible by 5):")
    for number in valid:
        print(f"  {number}")

# Real-world example: Configuration processing
def process_config():
    """Process configuration using generator expressions."""
    config_lines = [
        "host=localhost",
        "port=8080",
        "debug=true",
        "# This is a comment",
        "database=myapp",
        "",
        "timeout=30"
    ]
    
    # Filter and parse configuration
    non_empty = (line for line in config_lines if line.strip())
    non_comments = (line for line in non_empty if not line.startswith('#'))
    config_items = (line.split('=', 1) for line in non_comments if '=' in line)
    config_dict = {key.strip(): value.strip() for key, value in config_items}
    
    print("Processed configuration:")
    for key, value in config_dict.items():
        print(f"  {key}: {value}")

# Real-world example: Log analysis
def analyze_logs():
    """Analyze log entries using generator expressions."""
    log_entries = [
        "2024-01-01 10:00:00 INFO Application started",
        "2024-01-01 10:01:00 DEBUG User login: john",
        "2024-01-01 10:02:00 ERROR Database connection failed",
        "2024-01-01 10:03:00 INFO Retrying connection",
        "2024-01-01 10:04:00 ERROR Database connection failed",
        "2024-01-01 10:05:00 INFO Application shutdown"
    ]
    
    # Extract error messages
    error_entries = (entry for entry in log_entries if 'ERROR' in entry)
    error_messages = (entry.split('ERROR ')[1] for entry in error_entries)
    
    print("Error messages from logs:")
    for message in error_messages:
        print(f"  {message}")

# Real-world example: Number theory calculations
def number_theory():
    """Perform number theory calculations using generator expressions."""
    
    # Generate perfect squares up to 100
    squares = (i * i for i in range(1, 11))
    
    # Find perfect squares that are also perfect cubes
    perfect_powers = (x for x in squares if int(x ** (1/3)) ** 3 == x)
    
    print("Perfect squares that are also perfect cubes:")
    for number in perfect_powers:
        print(f"  {number}")

# Real-world example: Data aggregation
def aggregate_data():
    """Aggregate data using generator expressions."""
    sales_data = [
        {"product": "A", "quantity": 10, "price": 5.99},
        {"product": "B", "quantity": 5, "price": 12.99},
        {"product": "A", "quantity": 3, "price": 5.99},
        {"product": "C", "quantity": 8, "price": 7.99},
        {"product": "B", "quantity": 2, "price": 12.99}
    ]
    
    # Calculate total revenue per product
    revenues = (
        item["product"] 
        for item in sales_data 
    )
    
    # Group by product and calculate totals
    product_totals = {}
    for item in sales_data:
        product = item["product"]
        revenue = item["quantity"] * item["price"]
        product_totals[product] = product_totals.get(product, 0) + revenue
    
    print("Total revenue per product:")
    for product, total in product_totals.items():
        print(f"  {product}: ${total:.2f}")

if __name__ == "__main__":
    print("=== Generator Expressions Demo ===")
    
    generator_expression_examples()
    
    print("\n" + "="*50)
    print("Real-World Examples")
    print("="*50)
    
    process_large_dataset()
    
    print("\n" + "-"*30)
    text_processing_pipeline()
    
    print("\n" + "-"*30)
    try:
        process_files()
    except:
        print("Skipping file processing (no files found)")
    
    print("\n" + "-"*30)
    validate_data()
    
    print("\n" + "-"*30)
    process_config()
    
    print("\n" + "-"*30)
    analyze_logs()
    
    print("\n" + "-"*30)
    number_theory()
    
    print("\n" + "-"*30)
    aggregate_data()
