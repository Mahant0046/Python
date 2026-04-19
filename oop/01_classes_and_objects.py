"""
Classes and Objects
==================

Object-Oriented Programming fundamentals.
Classes are blueprints for creating objects with attributes and methods.
"""

# Basic class definition
class Person:
    """Simple Person class."""
    
    def __init__(self, name, age):
        """Initialize person with name and age."""
        self.name = name
        self.age = age
    
    def greet(self):
        """Greet the person."""
        return f"Hello, my name is {self.name} and I'm {self.age} years old."
    
    def celebrate_birthday(self):
        """Increase age by 1."""
        self.age += 1
        print(f"Happy birthday {self.name}! Now {self.age} years old.")

# Class with class attributes
class Car:
    """Car class with class attributes."""
    
    # Class attribute
    wheels = 4
    
    def __init__(self, make, model, year):
        """Initialize car with make, model, and year."""
        self.make = make
        self.model = model
        self.year = year
        self.speed = 0
    
    def accelerate(self, amount):
        """Increase speed."""
        self.speed += amount
        print(f"Accelerating to {self.speed} mph")
    
    def brake(self, amount):
        """Decrease speed."""
        self.speed = max(0, self.speed - amount)
        print(f"Braking to {self.speed} mph")
    
    def get_info(self):
        """Get car information."""
        return f"{self.year} {self.make} {self.model}"

# Class with private attributes
class BankAccount:
    """Bank account with private attributes."""
    
    def __init__(self, account_number, owner, balance=0):
        """Initialize bank account."""
        self.account_number = account_number
        self.owner = owner
        self._balance = balance  # Protected attribute
        self.__pin = "0000"  # Private attribute
    
    def deposit(self, amount):
        """Deposit money."""
        if amount > 0:
            self._balance += amount
            print(f"Deposited ${amount:.2f}. New balance: ${self._balance:.2f}")
        else:
            print("Deposit amount must be positive.")
    
    def withdraw(self, amount, pin):
        """Withdraw money with PIN verification."""
        if pin != self.__pin:
            print("Invalid PIN!")
            return False
        
        if amount > self._balance:
            print("Insufficient funds!")
            return False
        
        self._balance -= amount
        print(f"Withdrew ${amount:.2f}. New balance: ${self._balance:.2f}")
        return True
    
    def get_balance(self):
        """Get current balance."""
        return self._balance
    
    def change_pin(self, old_pin, new_pin):
        """Change PIN."""
        if old_pin == self.__pin:
            self.__pin = new_pin
            print("PIN changed successfully.")
        else:
            print("Invalid old PIN!")

# Class with static methods
class MathOperations:
    """Math operations class with static methods."""
    
    @staticmethod
    def add(a, b):
        """Add two numbers."""
        return a + b
    
    @staticmethod
    def multiply(a, b):
        """Multiply two numbers."""
        return a * b
    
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
    
    @classmethod
    def create_from_string(cls, operation_string):
        """Create operation from string."""
        parts = operation_string.split()
        if len(parts) == 3 and parts[1] in ['+', '*']:
            a, op, b = parts
            a, b = int(a), int(b)
            if op == '+':
                return cls.add(a, b)
            elif op == '*':
                return cls.multiply(a, b)
        return None

# Class with properties
class Temperature:
    """Temperature class with properties."""
    
    def __init__(self, celsius=0):
        """Initialize temperature."""
        self._celsius = celsius
    
    @property
    def celsius(self):
        """Get temperature in Celsius."""
        return self._celsius
    
    @celsius.setter
    def celsius(self, value):
        """Set temperature in Celsius."""
        if value < -273.15:
            raise ValueError("Temperature below absolute zero!")
        self._celsius = value
    
    @property
    def fahrenheit(self):
        """Get temperature in Fahrenheit."""
        return (self._celsius * 9/5) + 32
    
    @fahrenheit.setter
    def fahrenheit(self, value):
        """Set temperature in Fahrenheit."""
        celsius = (value - 32) * 5/9
        self.celsius = celsius
    
    @property
    def kelvin(self):
        """Get temperature in Kelvin."""
        return self._celsius + 273.15
    
    def __str__(self):
        """String representation."""
        return f"{self._celsius:.1f}°C"

# Real-world example: Student management
class Student:
    """Student class for academic management."""
    
    def __init__(self, student_id, name, major):
        """Initialize student."""
        self.student_id = student_id
        self.name = name
        self.major = major
        self.grades = []
        self.attendance = 0
        self.total_classes = 0
    
    def add_grade(self, course, grade):
        """Add grade for a course."""
        if 0 <= grade <= 100:
            self.grades.append({'course': course, 'grade': grade})
            print(f"Added grade {grade} for {course}")
        else:
            print("Grade must be between 0 and 100.")
    
    def record_attendance(self, attended=True):
        """Record class attendance."""
        self.total_classes += 1
        if attended:
            self.attendance += 1
    
    def get_gpa(self):
        """Calculate GPA from grades."""
        if not self.grades:
            return 0.0
        
        total = sum(g['grade'] for g in self.grades)
        return total / len(self.grades)
    
    def get_attendance_rate(self):
        """Calculate attendance rate."""
        if self.total_classes == 0:
            return 0.0
        return (self.attendance / self.total_classes) * 100
    
    def is_honor_roll(self):
        """Check if student is on honor roll."""
        return self.get_gpa() >= 3.5 and self.get_attendance_rate() >= 90
    
    def get_academic_status(self):
        """Get academic status."""
        gpa = self.get_gpa()
        attendance = self.get_attendance_rate()
        
        if gpa >= 3.5 and attendance >= 90:
            return "Excellent"
        elif gpa >= 3.0 and attendance >= 80:
            return "Good"
        elif gpa >= 2.0 and attendance >= 70:
            return "Satisfactory"
        else:
            return "Needs Improvement"

# Real-world example: Product inventory
class Product:
    """Product class for inventory management."""
    
    def __init__(self, product_id, name, price, quantity):
        """Initialize product."""
        self.product_id = product_id
        self.name = name
        self.price = price
        self.quantity = quantity
        self.min_stock = 10
        self.sales_history = []
    
    def add_stock(self, amount):
        """Add stock to product."""
        if amount > 0:
            self.quantity += amount
            print(f"Added {amount} units of {self.name}. New stock: {self.quantity}")
        else:
            print("Amount must be positive.")
    
    def sell(self, quantity):
        """Sell product quantity."""
        if quantity <= 0:
            print("Quantity must be positive.")
            return False
        
        if quantity > self.quantity:
            print(f"Insufficient stock. Only {self.quantity} available.")
            return False
        
        self.quantity -= quantity
        sale_amount = quantity * self.price
        self.sales_history.append({
            'quantity': quantity,
            'amount': sale_amount,
            'timestamp': self._get_timestamp()
        })
        
        print(f"Sold {quantity} units of {self.name} for ${sale_amount:.2f}")
        
        if self.quantity < self.min_stock:
            print(f"⚠️  Low stock warning: {self.quantity} units remaining")
        
        return True
    
    def update_price(self, new_price):
        """Update product price."""
        if new_price > 0:
            old_price = self.price
            self.price = new_price
            change = ((new_price - old_price) / old_price) * 100
            print(f"Updated {self.name} price: ${old_price:.2f} -> ${new_price:.2f} ({change:+.1f}%)")
        else:
            print("Price must be positive.")
    
    def get_total_value(self):
        """Get total value of inventory."""
        return self.quantity * self.price
    
    def is_low_stock(self):
        """Check if stock is low."""
        return self.quantity < self.min_stock
    
    def get_sales_summary(self):
        """Get sales summary."""
        if not self.sales_history:
            return "No sales recorded"
        
        total_sales = sum(sale['amount'] for sale in self.sales_history)
        total_units = sum(sale['quantity'] for sale in self.sales_history)
        
        return {
            'total_sales': total_sales,
            'total_units': total_units,
            'average_price': total_sales / total_units if total_units > 0 else 0,
            'transaction_count': len(self.sales_history)
        }
    
    def _get_timestamp(self):
        """Get current timestamp."""
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

if __name__ == "__main__":
    # Test basic classes
    print("=== Basic Class Examples ===")
    
    # Person class
    person = Person("Alice", 30)
    print(person.greet())
    person.celebrate_birthday()
    print(person.greet())
    
    # Car class
    car = Car("Toyota", "Camry", 2020)
    print(f"Car: {car.get_info()}")
    print(f"Number of wheels: {Car.wheels}")
    car.accelerate(50)
    car.brake(20)
    
    # Bank account
    account = BankAccount("123456", "John Doe", 1000)
    account.deposit(500)
    account.withdraw(200, "0000")
    account.change_pin("0000", "1234")
    account.withdraw(100, "1234")
    print(f"Current balance: ${account.get_balance():.2f}")
    
    # Math operations
    print(f"\nMath.add(5, 3) = {MathOperations.add(5, 3)}")
    print(f"Math.multiply(4, 6) = {MathOperations.multiply(4, 6)}")
    print(f"Math.factorial(5) = {MathOperations.factorial(5)}")
    print(f"Math.create_from_string('5 * 3') = {MathOperations.create_from_string('5 * 3')}")
    
    # Temperature class
    temp = Temperature(25)
    print(f"Temperature: {temp}")
    print(f"Fahrenheit: {temp.fahrenheit:.1f}°F")
    print(f"Kelvin: {temp.kelvin:.1f}°K")
    
    temp.fahrenheit = 86
    print(f"After setting to 86°F: {temp}")
    
    # Real-world examples
    print("\n=== Real-World Examples ===")
    
    # Student management
    print("\n--- Student Management ---")
    student = Student("S001", "Alice Johnson", "Computer Science")
    
    # Add grades
    student.add_grade("Math", 95)
    student.add_grade("Physics", 88)
    student.add_grade("Programming", 92)
    
    # Record attendance
    for i in range(20):
        student.record_attendance(True)  # Attended 20 classes
    
    for i in range(2):
        student.record_attendance(False)  # Missed 2 classes
    
    print(f"Student: {student.name}")
    print(f"GPA: {student.get_gpa():.2f}")
    print(f"Attendance: {student.get_attendance_rate():.1f}%")
    print(f"Academic Status: {student.get_academic_status()}")
    print(f"Honor Roll: {student.is_honor_roll()}")
    
    # Product inventory
    print("\n--- Product Inventory ---")
    product = Product("P001", "Laptop", 999.99, 15)
    
    # Sell some products
    product.sell(3)
    product.sell(5)
    product.sell(8)  # This should fail due to insufficient stock
    
    # Add more stock
    product.add_stock(20)
    
    # Update price
    product.update_price(899.99)
    
    # Get product info
    print(f"Product: {product.name}")
    print(f"Current stock: {product.quantity}")
    print(f"Total value: ${product.get_total_value():.2f}")
    print(f"Low stock: {product.is_low_stock()}")
    
    # Sales summary
    sales_summary = product.get_sales_summary()
    print(f"Sales summary: {sales_summary}")
