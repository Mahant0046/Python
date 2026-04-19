"""
Inventory Management System
========================

An inventory system for managing products, stock levels,
and generating reports. Demonstrates classes and data handling.

Features:
- Add, update, remove products
- Stock tracking and alerts
- Category-based reporting
- JSON persistence
"""

import json
import os
import datetime

class Product:
    """Individual product in inventory."""
    
    def __init__(self, product_id, name, category, price, stock_quantity):
        self.product_id = product_id
        self.name = name
        self.category = category
        self.price = price
        self.stock_quantity = stock_quantity
        self.min_stock_level = 10
        self.last_restocked = datetime.datetime.now()
    
    def add_stock(self, quantity):
        """Add stock to product."""
        if quantity <= 0:
            print("Quantity must be positive!")
            return False
        
        self.stock_quantity += quantity
        self.last_restocked = datetime.datetime.now()
        print(f"Added {quantity} units to {self.name}. Stock: {self.stock_quantity}")
        return True
    
    def remove_stock(self, quantity):
        """Remove stock from product."""
        if quantity <= 0:
            print("Quantity must be positive!")
            return False
        
        if quantity > self.stock_quantity:
            print(f"Insufficient stock! Only {self.stock_quantity} available.")
            return False
        
        self.stock_quantity -= quantity
        print(f"Removed {quantity} units from {self.name}. Stock: {self.stock_quantity}")
        return True
    
    def needs_reorder(self):
        """Check if product needs reordering."""
        return self.stock_quantity <= self.min_stock_level
    
    def get_value(self):
        """Get total value of product stock."""
        return self.price * self.stock_quantity
    
    def to_dict(self):
        """Convert product to dictionary."""
        return {
            'product_id': self.product_id,
            'name': self.name,
            'category': self.category,
            'price': self.price,
            'stock_quantity': self.stock_quantity,
            'min_stock_level': self.min_stock_level,
            'last_restocked': self.last_restocked.isoformat()
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create product from dictionary."""
        product = cls(
            data['product_id'],
            data['name'],
            data['category'],
            data['price'],
            data['stock_quantity']
        )
        product.min_stock_level = data.get('min_stock_level', 10)
        product.last_restocked = datetime.datetime.fromisoformat(data['last_restocked'])
        return product
    
    def __str__(self):
        return f"{self.name} ({self.product_id}) - {self.stock_quantity} units @ ${self.price:.2f}"

class Inventory:
    """Inventory management system."""
    
    def __init__(self, filename="inventory.json"):
        self.filename = filename
        self.products = {}
        self.next_product_id = 1
        self.load_inventory()
    
    def add_product(self, name, category, price, stock_quantity):
        """Add a new product to inventory."""
        product_id = f"PROD{self.next_product_id:04d}"
        self.next_product_id += 1
        
        product = Product(product_id, name, category, price, stock_quantity)
        self.products[product_id] = product
        self.save_inventory()
        
        print(f"Product added: {product}")
        return product
    
    def remove_product(self, product_id):
        """Remove a product from inventory."""
        if product_id in self.products:
            product_name = self.products[product_id].name
            del self.products[product_id]
            self.save_inventory()
            print(f"Product removed: {product_name}")
            return True
        else:
            print(f"Product {product_id} not found!")
            return False
    
    def update_stock(self, product_id, quantity, operation="add"):
        """Update product stock."""
        product = self.products.get(product_id)
        if not product:
            print(f"Product {product_id} not found!")
            return False
        
        if operation == "add":
            return product.add_stock(quantity)
        elif operation == "remove":
            return product.remove_stock(quantity)
        else:
            print("Invalid operation! Use 'add' or 'remove'")
            return False
    
    def get_product(self, product_id):
        """Get product by ID."""
        return self.products.get(product_id)
    
    def search_products(self, query):
        """Search products by name or category."""
        results = []
        query_lower = query.lower()
        
        for product in self.products.values():
            if (query_lower in product.name.lower() or 
                query_lower in product.category.lower()):
                results.append(product)
        
        return results
    
    def get_low_stock_products(self):
        """Get products that need reordering."""
        return [product for product in self.products.values() if product.needs_reorder()]
    
    def get_inventory_value(self):
        """Get total inventory value."""
        return sum(product.get_value() for product in self.products.values())
    
    def get_category_summary(self):
        """Get inventory summary by category."""
        categories = {}
        
        for product in self.products.values():
            cat = product.category
            if cat not in categories:
                categories[cat] = {'count': 0, 'value': 0, 'stock': 0}
            
            categories[cat]['count'] += 1
            categories[cat]['value'] += product.get_value()
            categories[cat]['stock'] += product.stock_quantity
        
        return categories
    
    def save_inventory(self):
        """Save inventory to file."""
        data = {product_id: product.to_dict() for product_id, product in self.products.items()}
        with open(self.filename, 'w') as file:
            json.dump(data, file, indent=2)
    
    def load_inventory(self):
        """Load inventory from file."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as file:
                    data = json.load(file)
                    self.products = {product_id: Product.from_dict(product_data) 
                                  for product_id, product_data in data.items()}
                
                # Update next_product_id
                if self.products:
                    max_id = max(int(pid.replace("PROD", "")) for pid in self.products.keys())
                    self.next_product_id = max_id + 1
                
            except (json.JSONDecodeError, KeyError):
                print("Error loading inventory file!")
                self.products = {}
        else:
            self.products = {}

def main():
    """Main function to run the inventory system."""
    inventory = Inventory()
    
    # Add sample products
    inventory.add_product("Laptop", "Electronics", 999.99, 15)
    inventory.add_product("Mouse", "Electronics", 29.99, 50)
    inventory.add_product("Desk Chair", "Furniture", 199.99, 8)
    inventory.add_product("Notebook", "Office Supplies", 4.99, 100)
    inventory.add_product("Coffee Maker", "Appliances", 79.99, 12)
    
    # Update stock
    inventory.update_stock("PROD0001", 5, "add")    # Add 5 laptops
    inventory.update_stock("PROD0002", 10, "remove") # Remove 10 mice
    
    # List all products
    print(f"\nAll products in inventory:")
    for product in inventory.products.values():
        print(f"  {product}")
    
    # Show low stock products
    print(f"\nLow stock products:")
    low_stock = inventory.get_low_stock_products()
    for product in low_stock:
        print(f"  {product} (Min level: {product.min_stock_level})")
    
    # Show category summary
    print(f"\nInventory by category:")
    categories = inventory.get_category_summary()
    for category, summary in categories.items():
        print(f"  {category}: {summary['count']} products, "
              f"{summary['stock']} units, ${summary['value']:.2f} value")
    
    # Search products
    print(f"\nSearch results for 'laptop':")
    results = inventory.search_products("laptop")
    for product in results:
        print(f"  {product}")
    
    # Show total value
    print(f"\nTotal inventory value: ${inventory.get_inventory_value():.2f}")
    
    # Interactive mode
    print(f"\nInteractive mode - Commands:")
    print("  add <name> <category> <price> <stock>")
    print("  update <product_id> <quantity> <add|remove>")
    print("  search <query>")
    print("  list")
    print("  quit")
    
    while True:
        try:
            command = input("\nInventory> ").strip().split()
            
            if not command:
                continue
            
            cmd = command[0].lower()
            
            if cmd == 'quit':
                print("Goodbye!")
                break
            elif cmd == 'add' and len(command) == 5:
                name, category, price, stock = command[1], command[2], command[3], command[4]
                try:
                    price = float(price)
                    stock = int(stock)
                    inventory.add_product(name, category, price, stock)
                except ValueError:
                    print("Invalid price or stock format!")
            
            elif cmd == 'update' and len(command) == 4:
                product_id, quantity, operation = command[1], command[2], command[3]
                try:
                    quantity = int(quantity)
                    inventory.update_stock(product_id, quantity, operation)
                except ValueError:
                    print("Invalid quantity format!")
            
            elif cmd == 'search' and len(command) == 2:
                query = command[1]
                results = inventory.search_products(query)
                print(f"Search results for '{query}':")
                for product in results:
                    print(f"  {product}")
            
            elif cmd == 'list':
                print("All products:")
                for product in inventory.products.values():
                    print(f"  {product}")
            
            else:
                print("Invalid command! Type 'quit' to exit.")
        
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break

if __name__ == "__main__":
    main()
