"""
Arithmetic Operators
===================

Mathematical operators for performing calculations.
Essential for numerical computations and data processing.
"""

# Basic arithmetic operations
def basic_arithmetic():
    """Demonstrate basic arithmetic operations."""
    print("=== Basic Arithmetic ===")
    
    a = 15
    b = 4
    
    print(f"a = {a}, b = {b}")
    print(f"a + b = {a + b}")  # Addition
    print(f"a - b = {a - b}")  # Subtraction
    print(f"a * b = {a * b}")  # Multiplication
    print(f"a / b = {a / b}")  # Division
    print(f"a // b = {a // b}")  # Floor division
    print(f"a % b = {a % b}")  # Modulo
    print(f"a ** b = {a ** b}")  # Exponentiation

# Order of operations
def order_of_operations():
    """Demonstrate order of operations."""
    print("\n=== Order of Operations ===")
    
    # Without parentheses
    result1 = 2 + 3 * 4
    print(f"2 + 3 * 4 = {result1}")  # 14, not 20
    
    # With parentheses
    result2 = (2 + 3) * 4
    print(f"(2 + 3) * 4 = {result2}")  # 20
    
    # Complex expression
    result3 = 10 + 2 * 3 - 4 / 2
    print(f"10 + 2 * 3 - 4 / 2 = {result3}")  # 14.0
    
    # With parentheses for clarity
    result4 = (10 + (2 * 3)) - (4 / 2)
    print(f"(10 + (2 * 3)) - (4 / 2) = {result4}")  # 14.0

# Working with different number types
def number_type_operations():
    """Demonstrate operations with different number types."""
    print("\n=== Number Type Operations ===")
    
    # Integer operations
    int_a = 7
    int_b = 3
    print(f"Integer: {int_a} + {int_b} = {int_a + int_b}")
    print(f"Integer division: {int_a} // {int_b} = {int_a // int_b}")
    print(f"Integer modulo: {int_a} % {int_b} = {int_a % int_b}")
    
    # Float operations
    float_a = 7.5
    float_b = 3.2
    print(f"Float: {float_a} + {float_b} = {float_a + float_b}")
    print(f"Float division: {float_a} / {float_b} = {float_a / float_b}")
    
    # Mixed operations
    mixed_result = int_a + float_b
    print(f"Mixed: {int_a} + {float_b} = {mixed_result} (type: {type(mixed_result)})")

# Real-world example: Shopping cart calculator
class ShoppingCartCalculator:
    """Calculate shopping cart totals."""
    
    def __init__(self):
        self.items = []
        self.prices = {}
    
    def add_item(self, item_name, price, quantity=1):
        """Add item to cart."""
        self.items.append({
            'name': item_name,
            'price': price,
            'quantity': quantity
        })
        print(f"Added {quantity}x {item_name} at ${price:.2f} each")
    
    def calculate_subtotal(self):
        """Calculate subtotal."""
        subtotal = 0
        for item in self.items:
            subtotal += item['price'] * item['quantity']
        return subtotal
    
    def calculate_tax(self, subtotal, tax_rate):
        """Calculate tax."""
        return subtotal * tax_rate
    
    def calculate_total(self, subtotal, tax):
        """Calculate total."""
        return subtotal + tax
    
    def display_receipt(self):
        """Display complete receipt."""
        print("\n=== Shopping Receipt ===")
        
        # Display items
        for item in self.items:
            item_total = item['price'] * item['quantity']
            print(f"{item['name']} x{item['quantity']}: ${item_total:.2f}")
        
        # Calculate totals
        subtotal = self.calculate_subtotal()
        tax_rate = 0.08  # 8% tax
        tax = self.calculate_tax(subtotal, tax_rate)
        total = self.calculate_total(subtotal, tax)
        
        print(f"\nSubtotal: ${subtotal:.2f}")
        print(f"Tax (8%): ${tax:.2f}")
        print(f"Total: ${total:.2f}")

# Real-world example: Temperature converter
class TemperatureConverter:
    """Convert between temperature scales."""
    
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
    
    @staticmethod
    def convert_all(temperature, from_scale):
        """Convert temperature to all scales."""
        if from_scale.lower() == 'c':
            c = temperature
            f = TemperatureConverter.celsius_to_fahrenheit(c)
            k = TemperatureConverter.celsius_to_kelvin(c)
        elif from_scale.lower() == 'f':
            c = TemperatureConverter.fahrenheit_to_celsius(temperature)
            f = temperature
            k = TemperatureConverter.celsius_to_kelvin(c)
        elif from_scale.lower() == 'k':
            c = TemperatureConverter.kelvin_to_celsius(temperature)
            f = TemperatureConverter.celsius_to_fahrenheit(c)
            k = temperature
        else:
            raise ValueError("Scale must be C, F, or K")
        
        return {
            'celsius': round(c, 2),
            'fahrenheit': round(f, 2),
            'kelvin': round(k, 2)
        }

# Real-world example: Area calculator
class AreaCalculator:
    """Calculate areas of different shapes."""
    
    @staticmethod
    def rectangle_area(length, width):
        """Calculate rectangle area."""
        return length * width
    
    @staticmethod
    def triangle_area(base, height):
        """Calculate triangle area."""
        return (base * height) / 2
    
    @staticmethod
    def circle_area(radius):
        """Calculate circle area."""
        import math
        return math.pi * (radius ** 2)
    
    @staticmethod
    def trapezoid_area(base1, base2, height):
        """Calculate trapezoid area."""
        return ((base1 + base2) * height) / 2

# Real-world example: Financial calculator
class FinancialCalculator:
    """Basic financial calculations."""
    
    @staticmethod
    def simple_interest(principal, rate, time):
        """Calculate simple interest."""
        return principal * (rate / 100) * time
    
    @staticmethod
    def compound_interest(principal, rate, time, compounds_per_year=1):
        """Calculate compound interest."""
        return principal * (1 + (rate / 100) / compounds_per_year) ** (compounds_per_year * time)
    
    @staticmethod
    def loan_payment(principal, annual_rate, years):
        """Calculate monthly loan payment."""
        monthly_rate = annual_rate / 12 / 100
        months = years * 12
        
        if monthly_rate == 0:
            return principal / months
        
        payment = principal * (monthly_rate * (1 + monthly_rate) ** months) / ((1 + monthly_rate) ** months - 1)
        return payment
    
    @staticmethod
    def roi(initial_value, final_value):
        """Calculate return on investment."""
        return ((final_value - initial_value) / initial_value) * 100

if __name__ == "__main__":
    # Run basic examples
    basic_arithmetic()
    order_of_operations()
    number_type_operations()
    
    # Real-world examples
    print("\n=== Real-World Examples ===")
    
    # Shopping cart
    print("\n--- Shopping Cart Calculator ---")
    cart = ShoppingCartCalculator()
    cart.add_item("Apple", 0.50, 6)
    cart.add_item("Bread", 2.99, 2)
    cart.add_item("Milk", 3.49, 1)
    cart.display_receipt()
    
    # Temperature conversion
    print("\n--- Temperature Converter ---")
    converter = TemperatureConverter()
    
    temps = [
        (25, 'C'),
        (77, 'F'),
        (298.15, 'K')
    ]
    
    for temp, scale in temps:
        converted = converter.convert_all(temp, scale)
        print(f"\n{temp}°{scale} converted:")
        print(f"  Celsius: {converted['celsius']}°C")
        print(f"  Fahrenheit: {converted['fahrenheit']}°F")
        print(f"  Kelvin: {converted['kelvin']}°K")
    
    # Area calculations
    print("\n--- Area Calculator ---")
    area_calc = AreaCalculator()
    
    rect_area = area_calc.rectangle_area(5, 3)
    tri_area = area_calc.triangle_area(4, 6)
    circle_area = area_calc.circle_area(2)
    
    print(f"Rectangle (5x3): {rect_area} square units")
    print(f"Triangle (base=4, height=6): {tri_area} square units")
    print(f"Circle (radius=2): {circle_area:.2f} square units")
    
    # Financial calculations
    print("\n--- Financial Calculator ---")
    finance = FinancialCalculator()
    
    # Simple interest
    simple_int = finance.simple_interest(1000, 5, 3)
    print(f"Simple interest on $1000 at 5% for 3 years: ${simple_int:.2f}")
    
    # Compound interest
    compound_int = finance.compound_interest(1000, 5, 3, 12)
    print(f"Compound interest on $1000 at 5% for 3 years (monthly): ${compound_int:.2f}")
    
    # Loan payment
    monthly_payment = finance.loan_payment(200000, 4.5, 30)
    print(f"Monthly payment for $200,000 loan at 4.5% for 30 years: ${monthly_payment:.2f}")
    
    # ROI
    investment_roi = finance.roi(10000, 12000)
    print(f"ROI on $10,000 investment that became $12,000: {investment_roi:.2f}%")
