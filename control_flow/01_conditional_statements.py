"""
Conditional Statements
====================

Control program flow based on conditions using if, elif, and else statements.
Essential for decision-making and branching logic in programs.
"""

# Basic if statement
def basic_if():
    """Demonstrate basic if statement."""
    print("=== Basic if Statement ===")
    
    age = 18
    
    if age >= 18:
        print("You are eligible to vote!")
    
    # Another example
    temperature = 25
    if temperature > 20:
        print("It's a warm day!")

# if-else statement
def if_else():
    """Demonstrate if-else statement."""
    print("\n=== if-else Statement ===")
    
    age = 16
    
    if age >= 18:
        print("You are eligible to vote!")
    else:
        print("You are not eligible to vote yet.")
    
    # Another example
    score = 85
    
    if score >= 60:
        print("You passed the exam!")
    else:
        print("You failed the exam.")

# if-elif-else statement
def if_elif_else():
    """Demonstrate if-elif-else statement."""
    print("\n=== if-elif-else Statement ===")
    
    score = 75
    
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"
    
    print(f"Score: {score}, Grade: {grade}")
    
    # Another example with age categories
    age = 25
    
    if age < 13:
        category = "Child"
    elif age < 20:
        category = "Teenager"
    elif age < 35:
        category = "Young Adult"
    elif age < 50:
        category = "Adult"
    else:
        category = "Senior"
    
    print(f"Age: {age}, Category: {category}")

# Nested if statements
def nested_if():
    """Demonstrate nested if statements."""
    print("\n=== Nested if Statements ===")
    
    age = 20
    has_license = True
    
    if age >= 18:
        print("You are old enough to drive.")
        if has_license:
            print("And you have a license!")
        else:
            print("But you need to get a license first.")
    else:
        print("You are too young to drive.")
    
    # Another example
    score = 85
    attendance = 90
    
    if score >= 60:
        print("You passed the exam.")
        if attendance >= 80:
            print("With good attendance!")
            if score >= 80:
                print("Excellent performance!")
            else:
                print("But performance could be better.")
        else:
            print("But attendance needs improvement.")
    else:
        print("You failed the exam.")

# Multiple conditions
def multiple_conditions():
    """Demonstrate multiple conditions."""
    print("\n=== Multiple Conditions ===")
    
    # Using 'and'
    age = 25
    has_license = True
    has_insurance = True
    
    if age >= 21 and has_license and has_insurance:
        print("You can rent a car!")
    else:
        print("You cannot rent a car.")
    
    # Using 'or'
    is_weekend = True
    is_holiday = False
    
    if is_weekend or is_holiday:
        print("Time to relax!")
    else:
        print("Time to work!")
    
    # Combining 'and' and 'or'
    is_student = True
    gpa = 3.8
    has_scholarship = False
    
    if (is_student and gpa >= 3.5) or has_scholarship:
        print("You qualify for financial aid!")
    else:
        print("You don't qualify for financial aid.")

# Real-world example: Login system
class LoginSystem:
    """Simple login system with conditions."""
    
    def __init__(self):
        self.users = {
            "admin": "admin123",
            "user1": "pass123",
            "alice": "alice456"
        }
        self.login_attempts = {}
    
    def login(self, username, password):
        """Attempt to login user."""
        print(f"Login attempt for user: {username}")
        
        # Check if username exists
        if username not in self.users:
            print("❌ Username not found!")
            return False
        
        # Check if account is locked
        attempts = self.login_attempts.get(username, 0)
        if attempts >= 3:
            print("❌ Account locked! Too many failed attempts.")
            return False
        
        # Check password
        if self.users[username] == password:
            print("✅ Login successful!")
            self.login_attempts[username] = 0  # Reset attempts
            return True
        else:
            print("❌ Incorrect password!")
            self.login_attempts[username] = attempts + 1
            
            # Show remaining attempts
            remaining = 3 - self.login_attempts[username]
            if remaining > 0:
                print(f"⚠️  {remaining} attempts remaining.")
            else:
                print("🔒 Account locked!")
            
            return False
    
    def reset_attempts(self, username):
        """Reset login attempts for user."""
        if username in self.login_attempts:
            del self.login_attempts[username]
            print(f"Login attempts reset for {username}")

# Real-world example: Shopping cart discount
class ShoppingCart:
    """Shopping cart with conditional discounts."""
    
    def __init__(self):
        self.items = []
        self.total = 0
    
    def add_item(self, name, price):
        """Add item to cart."""
        self.items.append({"name": name, "price": price})
        self.total += price
        print(f"Added {name}: ${price:.2f}")
    
    def calculate_discount(self):
        """Calculate discount based on conditions."""
        discount = 0
        discount_reason = ""
        
        # Quantity discount
        if len(self.items) >= 5:
            discount = max(discount, 0.10)  # 10% discount
            discount_reason = "Quantity discount (5+ items)"
        elif len(self.items) >= 3:
            discount = max(discount, 0.05)  # 5% discount
            discount_reason = "Quantity discount (3+ items)"
        
        # Total amount discount
        if self.total >= 100:
            discount = max(discount, 0.15)  # 15% discount
            discount_reason = "Total amount discount ($100+)"
        elif self.total >= 50:
            discount = max(discount, 0.10)  # 10% discount
            discount_reason = "Total amount discount ($50+)"
        
        # Special conditions
        has_expensive_item = any(item["price"] > 50 for item in self.items)
        if has_expensive_item and discount < 0.20:
            discount = 0.20  # 20% discount
            discount_reason = "Premium item discount"
        
        return discount, discount_reason
    
    def get_final_total(self):
        """Calculate final total with discount."""
        discount, reason = self.calculate_discount()
        discount_amount = self.total * discount
        final_total = self.total - discount_amount
        
        print(f"\n=== Receipt ===")
        print(f"Items: {len(self.items)}")
        print(f"Subtotal: ${self.total:.2f}")
        
        if discount > 0:
            print(f"Discount ({reason}): -${discount_amount:.2f}")
        
        print(f"Total: ${final_total:.2f}")
        return final_total

# Real-world example: Traffic light system
class TrafficLight:
    """Traffic light control system."""
    
    def __init__(self):
        self.current_light = "red"
        self.cars_waiting = 0
        self.pedestrians_waiting = 0
    
    def add_car(self):
        """Add car to intersection."""
        self.cars_waiting += 1
        print(f"Car added. Total cars waiting: {self.cars_waiting}")
    
    def add_pedestrian(self):
        """Add pedestrian to intersection."""
        self.pedestrians_waiting += 1
        print(f"Pedestrian added. Total pedestrians waiting: {self.pedestrians_waiting}")
    
    def change_light(self):
        """Change traffic light based on conditions."""
        print(f"\nCurrent light: {self.current_light}")
        print(f"Cars waiting: {self.cars_waiting}")
        print(f"Pedestrians waiting: {self.pedestrians_waiting}")
        
        # Light change logic
        if self.current_light == "red":
            if self.pedestrians_waiting > 0:
                self.current_light = "green_walk"
                print("🚶 Walk signal activated for pedestrians")
            elif self.cars_waiting >= 3:
                self.current_light = "green"
                print("🟢 Green light for cars")
            else:
                print("🔴 Red light continues (low traffic)")
        
        elif self.current_light == "green":
            if self.cars_waiting == 0:
                self.current_light = "yellow"
                print("🟡 Yellow light (no cars waiting)")
            else:
                print("🟢 Green light continues (cars still waiting)")
        
        elif self.current_light == "yellow":
            self.current_light = "red"
            print("🔴 Red light (yellow phase complete)")
        
        elif self.current_light == "green_walk":
            if self.pedestrians_waiting == 0:
                self.current_light = "red"
                print("🔴 Red light (pedestrians crossed)")
            else:
                print("🚶 Walk signal continues (pedestrians still crossing)")
        
        # Reset counters based on light
        if self.current_light == "green":
            # Simulate cars passing
            cars_passed = min(self.cars_waiting, 3)
            self.cars_waiting -= cars_passed
            print(f"Cars passed: {cars_passed}")
        
        elif self.current_light == "green_walk":
            # Simulate pedestrians crossing
            pedestrians_crossed = self.pedestrians_waiting
            self.pedestrians_waiting = 0
            print(f"Pedestrians crossed: {pedestrians_crossed}")
    
    def get_status(self):
        """Get current intersection status."""
        return {
            'light': self.current_light,
            'cars_waiting': self.cars_waiting,
            'pedestrians_waiting': self.pedestrians_waiting
        }

if __name__ == "__main__":
    # Run basic examples
    basic_if()
    if_else()
    if_elif_else()
    nested_if()
    multiple_conditions()
    
    # Real-world examples
    print("\n=== Real-World Examples ===")
    
    # Login system
    print("\n--- Login System ---")
    login_system = LoginSystem()
    
    # Test login attempts
    login_system.login("admin", "wrongpass")
    login_system.login("admin", "wrongpass")
    login_system.login("admin", "wrongpass")
    login_system.login("admin", "admin123")
    
    # Shopping cart
    print("\n--- Shopping Cart ---")
    cart = ShoppingCart()
    
    cart.add_item("Book", 25.99)
    cart.add_item("Pen", 2.50)
    cart.add_item("Notebook", 15.99)
    cart.add_item("Laptop", 899.99)
    cart.add_item("Mouse", 29.99)
    
    final_total = cart.get_final_total()
    
    # Traffic light
    print("\n--- Traffic Light System ---")
    traffic = TrafficLight()
    
    # Add traffic
    traffic.add_car()
    traffic.add_car()
    traffic.add_pedestrian()
    traffic.add_car()
    traffic.add_car()
    
    # Simulate light changes
    for i in range(5):
        traffic.change_light()
        print(f"\nStatus: {traffic.get_status()}")
