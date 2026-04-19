"""
Collections Basics
=================

Basic Python collection types: lists, tuples, sets, and dictionaries.
These are fundamental data structures for organizing and manipulating data.
"""

# List operations
def list_examples():
    """Demonstrate list operations."""
    print("=== List Examples ===")
    
    # Creating lists
    numbers = [1, 2, 3, 4, 5]
    mixed = [1, "hello", 3.14, True]
    empty = []
    
    print(f"Numbers: {numbers}")
    print(f"Mixed: {mixed}")
    print(f"Empty: {empty}")
    
    # List operations
    print(f"Length of numbers: {len(numbers)}")
    print(f"First element: {numbers[0]}")
    print(f"Last element: {numbers[-1]}")
    print(f"Slice [1:4]: {numbers[1:4]}")
    
    # Modifying lists
    numbers.append(6)
    print(f"After append(6): {numbers}")
    
    numbers.insert(2, 99)
    print(f"After insert(2, 99): {numbers}")
    
    numbers.remove(99)
    print(f"After remove(99): {numbers}")
    
    popped = numbers.pop()
    print(f"Popped: {popped}")
    print(f"After pop(): {numbers}")
    
    # List comprehensions
    squares = [x**2 for x in range(1, 6)]
    print(f"Squares: {squares}")
    
    evens = [x for x in numbers if x % 2 == 0]
    print(f"Even numbers: {evens}")

# Tuple operations
def tuple_examples():
    """Demonstrate tuple operations."""
    print("\n=== Tuple Examples ===")
    
    # Creating tuples
    point = (3, 4)
    single = (42,)
    empty = ()
    
    print(f"Point: {point}")
    print(f"Single: {single}")
    print(f"Empty: {empty}")
    
    # Tuple operations
    print(f"X coordinate: {point[0]}")
    print(f"Y coordinate: {point[1]}")
    print(f"Length: {len(point)}")
    
    # Tuple unpacking
    x, y = point
    print(f"Unpacked: x={x}, y={y}")
    
    # Immutable nature
    try:
        point[0] = 5
    except TypeError as e:
        print(f"Error: {e}")
    
    # Tuple methods
    print(f"Count of 3: {point.count(3)}")
    print(f"Index of 4: {point.index(4)}")

# Set operations
def set_examples():
    """Demonstrate set operations."""
    print("\n=== Set Examples ===")
    
    # Creating sets
    fruits = {"apple", "banana", "orange"}
    numbers = {1, 2, 3, 4, 5}
    empty = set()
    
    print(f"Fruits: {fruits}")
    print(f"Numbers: {numbers}")
    print(f"Empty: {empty}")
    
    # Set operations
    fruits.add("grape")
    print(f"After add('grape'): {fruits}")
    
    fruits.remove("banana")
    print(f"After remove('banana'): {fruits}")
    
    # Set methods
    print(f"Length: {len(fruits)}")
    print(f"'apple' in fruits: {'apple' in fruits}")
    
    # Set operations
    set1 = {1, 2, 3, 4}
    set2 = {3, 4, 5, 6}
    
    print(f"Set1: {set1}")
    print(f"Set2: {set2}")
    print(f"Union: {set1 | set2}")
    print(f"Intersection: {set1 & set2}")
    print(f"Difference: {set1 - set2}")
    print(f"Symmetric difference: {set1 ^ set2}")

# Dictionary operations
def dictionary_examples():
    """Demonstrate dictionary operations."""
    print("\n=== Dictionary Examples ===")
    
    # Creating dictionaries
    person = {"name": "Alice", "age": 25, "city": "New York"}
    empty = {}
    
    print(f"Person: {person}")
    print(f"Empty: {empty}")
    
    # Dictionary operations
    print(f"Name: {person['name']}")
    print(f"Age: {person.get('age', 'Not found')}")
    print(f"Email: {person.get('email', 'Not provided')}")
    
    # Modifying dictionaries
    person["email"] = "alice@example.com"
    print(f"After adding email: {person}")
    
    person["age"] = 26
    print(f"After updating age: {person}")
    
    del person["city"]
    print(f"After deleting city: {person}")
    
    # Dictionary methods
    print(f"Keys: {list(person.keys())}")
    print(f"Values: {list(person.values())}")
    print(f"Items: {list(person.items())}")
    
    # Dictionary comprehensions
    squares = {x: x**2 for x in range(1, 6)}
    print(f"Squares dictionary: {squares}")

# Real-world example: Shopping cart
class ShoppingCart:
    """Shopping cart using collections."""
    
    def __init__(self):
        self.items = []  # List of items
        self.quantities = {}  # Dictionary for quantities
    
    def add_item(self, item, quantity=1):
        """Add item to cart."""
        if item in self.quantities:
            self.quantities[item] += quantity
        else:
            self.items.append(item)
            self.quantities[item] = quantity
        print(f"Added {quantity}x {item} to cart")
    
    def remove_item(self, item):
        """Remove item from cart."""
        if item in self.quantities:
            self.items.remove(item)
            del self.quantities[item]
            print(f"Removed {item} from cart")
        else:
            print(f"{item} not in cart")
    
    def get_cart_total(self, prices):
        """Calculate total cost."""
        total = 0
        for item, quantity in self.quantities.items():
            if item in prices:
                total += prices[item] * quantity
        return total
    
    def display_cart(self):
        """Display cart contents."""
        print("Shopping Cart:")
        for item, quantity in self.quantities.items():
            print(f"  {item}: {quantity}")

# Real-world example: Student grades
class GradeBook:
    """Grade book using dictionaries."""
    
    def __init__(self):
        self.students = {}  # Dictionary of student grades
    
    def add_student(self, name, grades=None):
        """Add student with grades."""
        if grades is None:
            grades = []
        self.students[name] = grades
        print(f"Added student: {name}")
    
    def add_grade(self, student_name, grade):
        """Add grade for student."""
        if student_name in self.students:
            self.students[student_name].append(grade)
            print(f"Added grade {grade} for {student_name}")
        else:
            print(f"Student {student_name} not found")
    
    def get_average(self, student_name):
        """Get average grade for student."""
        if student_name in self.students and self.students[student_name]:
            grades = self.students[student_name]
            return sum(grades) / len(grades)
        return 0
    
    def get_class_average(self):
        """Get class average."""
        all_grades = []
        for grades in self.students.values():
            all_grades.extend(grades)
        
        if all_grades:
            return sum(all_grades) / len(all_grades)
        return 0
    
    def get_highest_average(self):
        """Get student with highest average."""
        highest_avg = 0
        top_student = None
        
        for student_name in self.students:
            avg = self.get_average(student_name)
            if avg > highest_avg:
                highest_avg = avg
                top_student = student_name
        
        return top_student, highest_avg

# Real-world example: Contact list
class ContactList:
    """Contact list using sets and dictionaries."""
    
    def __init__(self):
        self.contacts = {}  # Dictionary of contact info
        self.categories = set()  # Set of categories
    
    def add_contact(self, name, phone, email, category="General"):
        """Add contact to list."""
        self.contacts[name] = {
            "phone": phone,
            "email": email,
            "category": category
        }
        self.categories.add(category)
        print(f"Added contact: {name}")
    
    def find_contact(self, name):
        """Find contact by name."""
        if name in self.contacts:
            return self.contacts[name]
        return None
    
    def get_contacts_by_category(self, category):
        """Get all contacts in category."""
        return {
            name: info for name, info in self.contacts.items()
            if info["category"] == category
        }
    
    def get_all_categories(self):
        """Get all unique categories."""
        return list(self.categories)
    
    def search_contacts(self, query):
        """Search contacts by name."""
        results = {}
        for name, info in self.contacts.items():
            if query.lower() in name.lower():
                results[name] = info
        return results
    
    def display_contact(self, name):
        """Display contact information."""
        contact = self.find_contact(name)
        if contact:
            print(f"Name: {name}")
            print(f"Phone: {contact['phone']}")
            print(f"Email: {contact['email']}")
            print(f"Category: {contact['category']}")
        else:
            print(f"Contact {name} not found")

if __name__ == "__main__":
    # Run all examples
    list_examples()
    tuple_examples()
    set_examples()
    dictionary_examples()
    
    # Real-world examples
    print("\n=== Real-World Examples ===")
    
    # Shopping cart
    print("\n--- Shopping Cart ---")
    cart = ShoppingCart()
    prices = {"apple": 0.5, "banana": 0.3, "milk": 2.5, "bread": 1.8}
    
    cart.add_item("apple", 3)
    cart.add_item("banana", 2)
    cart.add_item("milk", 1)
    cart.display_cart()
    
    total = cart.get_cart_total(prices)
    print(f"Total: ${total:.2f}")
    
    # Grade book
    print("\n--- Grade Book ---")
    gradebook = GradeBook()
    gradebook.add_student("Alice", [85, 92, 78])
    gradebook.add_student("Bob", [90, 88, 95])
    gradebook.add_student("Charlie", [75, 82, 80])
    
    print(f"Alice's average: {gradebook.get_average('Alice'):.1f}")
    print(f"Class average: {gradebook.get_class_average():.1f}")
    
    top_student, top_avg = gradebook.get_highest_average()
    print(f"Top student: {top_student} ({top_avg:.1f})")
    
    # Contact list
    print("\n--- Contact List ---")
    contacts = ContactList()
    contacts.add_contact("Alice", "555-1234", "alice@email.com", "Friends")
    contacts.add_contact("Bob", "555-5678", "bob@email.com", "Work")
    contacts.add_contact("Charlie", "555-9012", "charlie@email.com", "Friends")
    
    contacts.display_contact("Alice")
    
    work_contacts = contacts.get_contacts_by_category("Work")
    print(f"Work contacts: {list(work_contacts.keys())}")
    
    search_results = contacts.search_contacts("a")
    print(f"Search results for 'a': {list(search_results.keys())}")
