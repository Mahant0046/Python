"""
JSON and CSV File Handling
==========================

This module covers working with JSON and CSV file formats,
which are commonly used for data storage and exchange.

Topics Covered:
- JSON read/write operations
- CSV read/write operations
- Data validation
- Error handling for file formats
"""

import json
import csv
import os

# JSON Operations
def write_json_data():
    """Write data to JSON file."""
    data = {
        "users": [
            {"id": 1, "name": "Alice", "email": "alice@example.com", "age": 30},
            {"id": 2, "name": "Bob", "email": "bob@example.com", "age": 25},
            {"id": 3, "name": "Charlie", "email": "charlie@example.com", "age": 35}
        ],
        "settings": {
            "app_name": "User Manager",
            "version": "1.0.0",
            "max_users": 100
        }
    }
    
    with open("users.json", "w") as file:
        json.dump(data, file, indent=2)
        print("Created users.json")

def read_json_data():
    """Read data from JSON file."""
    try:
        with open("users.json", "r") as file:
            data = json.load(file)
            print("Loaded JSON data:")
            print(f"App: {data['settings']['app_name']}")
            print(f"Users: {len(data['users'])}")
            for user in data['users']:
                print(f"  - {user['name']} ({user['age']}) - {user['email']}")
            return data
    except FileNotFoundError:
        print("JSON file not found!")
        return None
    except json.JSONDecodeError as e:
        print(f"JSON decode error: {e}")
        return None

# CSV Operations
def write_csv_data():
    """Write data to CSV file."""
    data = [
        ["Name", "Email", "Age", "Department"],
        ["Alice Johnson", "alice@example.com", "30", "Engineering"],
        ["Bob Smith", "bob@example.com", "25", "Marketing"],
        ["Charlie Brown", "charlie@example.com", "35", "Sales"],
        ["Diana Davis", "diana@example.com", "28", "HR"]
    ]
    
    with open("employees.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(data)
        print("Created employees.csv")

def read_csv_data():
    """Read data from CSV file."""
    try:
        with open("employees.csv", "r") as file:
            reader = csv.reader(file)
            rows = list(reader)
            
            print("Loaded CSV data:")
            header = rows[0]
            print(f"Columns: {', '.join(header)}")
            
            for row in rows[1:]:
                name, email, age, dept = row
                print(f"  - {name} ({age}) - {dept} - {email}")
            
            return rows
    except FileNotFoundError:
        print("CSV file not found!")
        return []

# CSV with DictWriter
def write_csv_with_dict():
    """Write CSV using DictWriter."""
    employees = [
        {"name": "Alice Johnson", "email": "alice@example.com", "age": 30, "salary": 75000},
        {"name": "Bob Smith", "email": "bob@example.com", "age": 25, "salary": 65000},
        {"name": "Charlie Brown", "email": "charlie@example.com", "age": 35, "salary": 80000}
    ]
    
    with open("employees_dict.csv", "w", newline="") as file:
        fieldnames = ["name", "email", "age", "salary"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(employees)
        print("Created employees_dict.csv")

def read_csv_with_dict():
    """Read CSV using DictReader."""
    try:
        with open("employees_dict.csv", "r") as file:
            reader = csv.DictReader(file)
            employees = list(reader)
            
            print("Loaded CSV with DictReader:")
            for emp in employees:
                print(f"  - {emp['name']}: ${emp['salary']} ({emp['age']} years)")
            
            return employees
    except FileNotFoundError:
        print("CSV file not found!")
        return []

# Real-world example: Product catalog
def save_product_catalog():
    """Save product catalog to JSON."""
    products = [
        {"id": "P001", "name": "Laptop", "price": 999.99, "category": "Electronics", "stock": 15},
        {"id": "P002", "name": "Mouse", "price": 29.99, "category": "Electronics", "stock": 50},
        {"id": "P003", "name": "Keyboard", "price": 79.99, "category": "Electronics", "stock": 25},
        {"id": "P004", "name": "Monitor", "price": 299.99, "category": "Electronics", "stock": 10}
    ]
    
    catalog = {
        "last_updated": "2024-01-15",
        "total_products": len(products),
        "products": products
    }
    
    with open("product_catalog.json", "w") as file:
        json.dump(catalog, file, indent=2)
        print("Saved product catalog")

def load_product_catalog():
    """Load and analyze product catalog."""
    try:
        with open("product_catalog.json", "r") as file:
            catalog = json.load(file)
            
            print(f"Product Catalog (updated: {catalog['last_updated']})")
            print(f"Total products: {catalog['total_products']}")
            
            # Analyze categories
            categories = {}
            total_value = 0
            
            for product in catalog['products']:
                cat = product['category']
                if cat not in categories:
                    categories[cat] = {"count": 0, "value": 0}
                
                categories[cat]['count'] += 1
                categories[cat]['value'] += product['price'] * product['stock']
                total_value += product['price'] * product['stock']
            
            print("\nBy category:")
            for cat, info in categories.items():
                print(f"  {cat}: {info['count']} products, ${info['value']:.2f} value")
            
            print(f"\nTotal inventory value: ${total_value:.2f}")
            return catalog
    
    except FileNotFoundError:
        print("Product catalog not found!")
        return None

# Real-world example: Sales report
def generate_sales_report():
    """Generate sales report in CSV format."""
    sales_data = [
        ["Date", "Product", "Quantity", "Unit Price", "Total"],
        ["2024-01-01", "Laptop", 2, 999.99, 1999.98],
        ["2024-01-02", "Mouse", 5, 29.99, 149.95],
        ["2024-01-03", "Keyboard", 3, 79.99, 239.97],
        ["2024-01-04", "Monitor", 1, 299.99, 299.99]
    ]
    
    with open("sales_report.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(sales_data)
        print("Generated sales_report.csv")

def analyze_sales_report():
    """Analyze sales report from CSV."""
    try:
        with open("sales_report.csv", "r") as file:
            reader = csv.DictReader(file)
            sales = list(reader)
            
            total_revenue = 0
            total_units = 0
            product_sales = {}
            
            for sale in sales:
                if sale['Product'] != 'Product':  # Skip header
                    quantity = int(sale['Quantity'])
                    unit_price = float(sale['Unit Price'])
                    total = float(sale['Total'])
                    
                    total_revenue += total
                    total_units += quantity
                    
                    if sale['Product'] not in product_sales:
                        product_sales[sale['Product']] = {"units": 0, "revenue": 0}
                    
                    product_sales[sale['Product']]['units'] += quantity
                    product_sales[sale['Product']]['revenue'] += total
            
            print(f"Sales Analysis:")
            print(f"Total revenue: ${total_revenue:.2f}")
            print(f"Total units sold: {total_units}")
            print(f"Average sale: ${total_revenue / len(sales):.2f}")
            
            print("\nTop products by revenue:")
            sorted_products = sorted(product_sales.items(), key=lambda x: x[1]['revenue'], reverse=True)
            for product, data in sorted_products[:3]:
                print(f"  {product}: {data['units']} units, ${data['revenue']:.2f}")
            
            return sales
    
    except FileNotFoundError:
        print("Sales report not found!")
        return []

# Real-world example: Configuration management
def save_config():
    """Save configuration to JSON."""
    config = {
        "database": {
            "host": "localhost",
            "port": 5432,
            "name": "myapp_db",
            "username": "admin"
        },
        "api": {
            "base_url": "https://api.example.com",
            "timeout": 30,
            "retries": 3
        },
        "features": {
            "enable_logging": True,
            "debug_mode": False,
            "max_file_size": 10485760
        }
    }
    
    with open("app_config.json", "w") as file:
        json.dump(config, file, indent=2)
        print("Saved configuration")

def load_config():
    """Load and validate configuration."""
    try:
        with open("app_config.json", "r") as file:
            config = json.load(file)
            
            # Validate required fields
            required_db_fields = ['host', 'port', 'name']
            for field in required_db_fields:
                if field not in config['database']:
                    print(f"Missing required database field: {field}")
                    return None
            
            # Validate data types
            if not isinstance(config['api']['timeout'], int):
                print("API timeout must be an integer")
                return None
            
            print("Configuration loaded successfully:")
            print(f"Database: {config['database']['host']}:{config['database']['port']}/{config['database']['name']}")
            print(f"API: {config['api']['base_url']} (timeout: {config['api']['timeout']}s)")
            print(f"Features: Logging {'enabled' if config['features']['enable_logging'] else 'disabled'}")
            
            return config
    
    except FileNotFoundError:
        print("Configuration file not found!")
        return None
    except json.JSONDecodeError as e:
        print(f"Invalid JSON in config: {e}")
        return None

# Main demonstration
if __name__ == "__main__":
    print("=== JSON and CSV File Handling Demo ===")
    
    # JSON operations
    print("\n--- JSON Operations ---")
    write_json_data()
    json_data = read_json_data()
    
    # CSV operations
    print("\n--- CSV Operations ---")
    write_csv_data()
    csv_data = read_csv_data()
    
    print("\n--- CSV Dict Operations ---")
    write_csv_with_dict()
    csv_dict_data = read_csv_with_dict()
    
    # Real-world examples
    print("\n--- Real-world: Product Catalog ---")
    save_product_catalog()
    catalog = load_product_catalog()
    
    print("\n--- Real-world: Sales Report ---")
    generate_sales_report()
    analyze_sales_report()
    
    print("\n--- Real-world: Configuration Management ---")
    save_config()
    config = load_config()
    
    # Cleanup
    files_to_remove = ["users.json", "employees.csv", "employees_dict.csv", 
                     "product_catalog.json", "sales_report.csv", "app_config.json"]
    for file in files_to_remove:
        if os.path.exists(file):
            os.remove(file)
            print(f"Cleaned up: {file}")
