"""
Loops
======

Iterative control structures for repeating operations.
Essential for processing collections and repetitive tasks.
"""

# Basic for loop
def basic_for_loop():
    """Demonstrate basic for loop."""
    print("=== Basic for Loop ===")
    
    # Loop over list
    fruits = ["apple", "banana", "orange"]
    print("Fruits:")
    for fruit in fruits:
        print(f"  {fruit}")
    
    # Loop over range
    print("\nNumbers 1-5:")
    for i in range(1, 6):
        print(f"  {i}")
    
    # Loop over string
    print("\nCharacters in 'hello':")
    for char in "hello":
        print(f"  {char}")

# while loop
def basic_while_loop():
    """Demonstrate basic while loop."""
    print("\n=== Basic while Loop ===")
    
    # Count down
    count = 5
    print("Countdown:")
    while count > 0:
        print(f"  {count}")
        count -= 1
    print("  Lift off!")
    
    # Sum numbers
    total = 0
    num = 1
    print("\nSum of first 5 numbers:")
    while num <= 5:
        total += num
        num += 1
    print(f"  Total: {total}")

# Loop control statements
def loop_control():
    """Demonstrate break and continue."""
    print("\n=== Loop Control Statements ===")
    
    # Break example
    print("Break example (stop at 3):")
    for i in range(1, 10):
        if i == 4:
            break
        print(f"  {i}")
    
    # Continue example
    print("\nContinue example (skip 3):")
    for i in range(1, 6):
        if i == 3:
            continue
        print(f"  {i}")
    
    # Break in while loop
    print("\nBreak in while loop:")
    count = 1
    while True:
        if count > 5:
            break
        print(f"  {count}")
        count += 1

# Nested loops
def nested_loops():
    """Demonstrate nested loops."""
    print("\n=== Nested Loops ===")
    
    # Multiplication table
    print("Multiplication table (1-3):")
    for i in range(1, 4):
        row = []
        for j in range(1, 4):
            product = i * j
            row.append(f"{product:3}")
        print(f"  {' '.join(row)}")
    
    # Pattern printing
    print("\nTriangle pattern:")
    for i in range(1, 5):
        line = ""
        for j in range(i):
            line += "* "
        print(f"  {line}")

# Loop with else clause
def loop_with_else():
    """Demonstrate loop with else clause."""
    print("\n=== Loop with Else Clause ===")
    
    # For loop with else (executed normally)
    print("For loop completed normally:")
    for i in range(1, 4):
        print(f"  {i}")
    else:
        print("  Loop completed normally!")
    
    # For loop with else (broken)
    print("\nFor loop broken:")
    for i in range(1, 10):
        if i == 4:
            break
        print(f"  {i}")
    else:
        print("  This won't print!")
    
    # While loop with else
    print("\nWhile loop with else:")
    count = 1
    while count <= 3:
        print(f"  {count}")
        count += 1
    else:
        print("  While loop completed!")

# Real-world example: Inventory management
class InventoryManager:
    """Manage inventory using loops."""
    
    def __init__(self):
        self.products = {}
        self.low_stock_threshold = 5
    
    def add_product(self, name, quantity, price):
        """Add product to inventory."""
        if name in self.products:
            self.products[name]['quantity'] += quantity
        else:
            self.products[name] = {
                'quantity': quantity,
                'price': price
            }
        print(f"Added {name}: {quantity} units at ${price:.2f} each")
    
    def display_inventory(self):
        """Display all products."""
        print("\n=== Inventory ===")
        total_value = 0
        
        for product_name, info in self.products.items():
            quantity = info['quantity']
            price = info['price']
            value = quantity * price
            total_value += value
            
            status = "LOW" if quantity < self.low_stock_threshold else "OK"
            print(f"{product_name:12} | Qty: {quantity:3} | Price: ${price:6.2f} | Value: ${value:8.2f} | {status}")
        
        print("-" * 50)
        print(f"{'Total Value':12} | {'':3} | {'':6} | ${total_value:8.2f}")
    
    def find_low_stock(self):
        """Find products with low stock."""
        low_stock = []
        
        for product_name, info in self.products.items():
            if info['quantity'] < self.low_stock_threshold:
                low_stock.append(product_name)
        
        return low_stock
    
    def restock_product(self, name, quantity):
        """Restock a product."""
        if name in self.products:
            self.products[name]['quantity'] += quantity
            print(f"Restocked {name}: +{quantity} units")
        else:
            print(f"Product {name} not found in inventory")
    
    def apply_price_increase(self, percentage):
        """Apply price increase to all products."""
        print(f"\nApplying {percentage}% price increase:")
        
        for product_name, info in self.products.items():
            old_price = info['price']
            new_price = old_price * (1 + percentage / 100)
            self.products[product_name]['price'] = new_price
            print(f"{product_name}: ${old_price:.2f} -> ${new_price:.2f}")

# Real-world example: User activity tracker
class ActivityTracker:
    """Track user activities using loops."""
    
    def __init__(self):
        self.activities = []
        self.daily_goals = {
            'steps': 10000,
            'water': 8,
            'exercise': 30
        }
    
    def add_activity(self, day, activity_type, amount):
        """Add activity for a day."""
        self.activities.append({
            'day': day,
            'type': activity_type,
            'amount': amount
        })
        print(f"Added {activity_type}: {amount} on day {day}")
    
    def get_weekly_summary(self):
        """Get summary for last 7 days."""
        if not self.activities:
            return "No activities recorded"
        
        # Get last 7 days of activities
        recent_activities = self.activities[-7:]
        
        # Calculate totals
        totals = {}
        for activity in recent_activities:
            activity_type = activity['type']
            amount = activity['amount']
            
            if activity_type in totals:
                totals[activity_type] += amount
            else:
                totals[activity_type] = amount
        
        return totals
    
    def check_goals(self, totals):
        """Check if daily goals are met."""
        print("\n=== Goal Check ===")
        
        for goal_type, goal_amount in self.daily_goals.items():
            if goal_type in totals:
                average = totals[goal_type] / 7  # Daily average
                met = average >= goal_amount
                status = "✅ MET" if met else "❌ NOT MET"
                print(f"{goal_type.title():10} | Goal: {goal_amount:5} | Avg: {average:5.1f} | {status}")
            else:
                print(f"{goal_type.title():10} | Goal: {goal_amount:5} | Avg: {'N/A':5} | ❌ NO DATA")
    
    def find_most_active_day(self):
        """Find the most active day."""
        if not self.activities:
            return None
        
        day_totals = {}
        
        # Calculate total activity per day
        for activity in self.activities:
            day = activity['day']
            amount = activity['amount']
            
            if day in day_totals:
                day_totals[day] += amount
            else:
                day_totals[day] = amount
        
        # Find day with maximum activity
        most_active_day = max(day_totals, key=day_totals.get)
        return most_active_day, day_totals[most_active_day]
    
    def display_activity_report(self):
        """Display comprehensive activity report."""
        print("\n=== Activity Report ===")
        
        # Weekly summary
        weekly_totals = self.get_weekly_summary()
        self.check_goals(weekly_totals)
        
        # Most active day
        most_active_day, total = self.find_most_active_day()
        if most_active_day:
            print(f"\nMost active day: {most_active_day} (Total: {total})")
        
        # Recent activities
        print("\nRecent activities:")
        for activity in self.activities[-5:]:
            print(f"  Day {activity['day']}: {activity['type']} - {activity['amount']}")

# Real-world example: Data processor
class DataProcessor:
    """Process data using various loop patterns."""
    
    def __init__(self):
        self.data = []
    
    def add_data_point(self, value):
        """Add data point."""
        self.data.append(value)
    
    def calculate_statistics(self):
        """Calculate basic statistics."""
        if not self.data:
            return None
        
        total = 0
        count = 0
        maximum = self.data[0]
        minimum = self.data[0]
        
        for value in self.data:
            total += value
            count += 1
            if value > maximum:
                maximum = value
            if value < minimum:
                minimum = value
        
        average = total / count
        
        return {
            'count': count,
            'total': total,
            'average': average,
            'maximum': maximum,
            'minimum': minimum
        }
    
    def find_outliers(self, threshold=2):
        """Find outliers using standard deviation."""
        if len(self.data) < 2:
            return []
        
        stats = self.calculate_statistics()
        mean = stats['average']
        
        # Calculate standard deviation
        variance = 0
        for value in self.data:
            variance += (value - mean) ** 2
        
        std_dev = (variance / len(self.data)) ** 0.5
        
        # Find outliers
        outliers = []
        for value in self.data:
            if abs(value - mean) > threshold * std_dev:
                outliers.append(value)
        
        return outliers
    
    def filter_data(self, min_value=None, max_value=None):
        """Filter data within range."""
        filtered = []
        
        for value in self.data:
            if min_value is not None and value < min_value:
                continue
            if max_value is not None and value > max_value:
                continue
            filtered.append(value)
        
        return filtered
    
    def process_batches(self, batch_size=3):
        """Process data in batches."""
        batches = []
        current_batch = []
        
        for i, value in enumerate(self.data):
            current_batch.append(value)
            
            # Create batch when full or at end
            if len(current_batch) == batch_size or i == len(self.data) - 1:
                batch_avg = sum(current_batch) / len(current_batch)
                batches.append({
                    'batch': current_batch.copy(),
                    'average': batch_avg
                })
                current_batch.clear()
        
        return batches
    
    def display_analysis(self):
        """Display complete data analysis."""
        print("=== Data Analysis ===")
        
        if not self.data:
            print("No data to analyze")
            return
        
        # Basic statistics
        stats = self.calculate_statistics()
        print(f"Count: {stats['count']}")
        print(f"Total: {stats['total']:.2f}")
        print(f"Average: {stats['average']:.2f}")
        print(f"Maximum: {stats['maximum']:.2f}")
        print(f"Minimum: {stats['minimum']:.2f}")
        
        # Outliers
        outliers = self.find_outliers()
        if outliers:
            print(f"Outliers: {outliers}")
        else:
            print("No outliers found")
        
        # Batches
        batches = self.process_batches()
        print(f"\nBatch Analysis (size 3):")
        for i, batch in enumerate(batches, 1):
            print(f"  Batch {i}: {batch['batch']} -> Avg: {batch['average']:.2f}")

if __name__ == "__main__":
    # Run basic examples
    basic_for_loop()
    basic_while_loop()
    loop_control()
    nested_loops()
    loop_with_else()
    
    # Real-world examples
    print("\n=== Real-World Examples ===")
    
    # Inventory management
    print("\n--- Inventory Management ---")
    inventory = InventoryManager()
    
    inventory.add_product("Laptop", 3, 999.99)
    inventory.add_product("Mouse", 15, 25.99)
    inventory.add_product("Keyboard", 8, 79.99)
    inventory.add_product("Monitor", 2, 299.99)
    
    inventory.display_inventory()
    
    low_stock = inventory.find_low_stock()
    if low_stock:
        print(f"\nLow stock items: {low_stock}")
    
    inventory.restock_product("Monitor", 5)
    inventory.apply_price_increase(10)
    
    # Activity tracker
    print("\n--- Activity Tracker ---")
    tracker = ActivityTracker()
    
    # Add activities for a week
    activities = [
        (1, "steps", 8000),
        (1, "water", 7),
        (1, "exercise", 45),
        (2, "steps", 12000),
        (2, "water", 9),
        (2, "exercise", 20),
        (3, "steps", 6000),
        (3, "water", 6),
        (3, "exercise", 60),
        (4, "steps", 11000),
        (4, "water", 8),
        (4, "exercise", 30),
        (5, "steps", 9000),
        (5, "water", 10),
        (5, "exercise", 15),
    ]
    
    for day, activity_type, amount in activities:
        tracker.add_activity(day, activity_type, amount)
    
    tracker.display_activity_report()
    
    # Data processor
    print("\n--- Data Processor ---")
    processor = DataProcessor()
    
    # Add sample data
    sample_data = [23, 25, 21, 27, 22, 26, 24, 28, 20, 25, 23, 27, 21, 29, 24]
    for value in sample_data:
        processor.add_data_point(value)
    
    processor.display_analysis()
