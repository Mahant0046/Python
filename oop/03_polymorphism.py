"""
Polymorphism
=============

Polymorphism allows objects of different classes to be treated as objects
of a common superclass. This module covers method overriding and duck typing.

Topics Covered:
- Method overriding
- Duck typing
- Abstract base classes
- Interface-like behavior
"""

# Polymorphism with inheritance
class Shape:
    """Base shape class."""
    
    def area(self):
        """Calculate area (to be overridden)."""
        raise NotImplementedError("Subclasses must implement area method")
    
    def perimeter(self):
        """Calculate perimeter (to be overridden)."""
        raise NotImplementedError("Subclasses must implement perimeter method")
    
    def describe(self):
        """Describe the shape."""
        return "This is a geometric shape"

class Rectangle(Shape):
    """Rectangle class."""
    
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)
    
    def describe(self):
        return f"Rectangle {self.width}×{self.height}"

class Circle(Shape):
    """Circle class."""
    
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        import math
        return math.pi * self.radius ** 2
    
    def perimeter(self):
        import math
        return 2 * math.pi * self.radius
    
    def describe(self):
        return f"Circle with radius {self.radius}"

class Triangle(Shape):
    """Triangle class."""
    
    def __init__(self, base, height):
        self.base = base
        self.height = height
    
    def area(self):
        return 0.5 * self.base * self.height
    
    def perimeter(self):
        # Simplified: assuming isosceles triangle
        side = (self.base ** 2 + self.height ** 2) ** 0.5
        return self.base + 2 * side
    
    def describe(self):
        return f"Triangle with base {self.base} and height {self.height}"

# Polymorphic function
def calculate_shape_properties(shape):
    """Calculate properties of any shape."""
    print(f"\n{shape.describe()}:")
    print(f"  Area: {shape.area():.2f}")
    print(f"  Perimeter: {shape.perimeter():.2f}")

# Using polymorphism
print("=== Polymorphism Examples ===")
shapes = [
    Rectangle(5, 3),
    Circle(4),
    Triangle(6, 4)
]

for shape in shapes:
    calculate_shape_properties(shape)

# Duck typing example
class Duck:
    """Duck class."""
    
    def quack(self):
        return "Quack!"
    
    def fly(self):
        return "Duck flying!"

class Person:
    """Person class that can act like a duck."""
    
    def quack(self):
        return "Person imitating duck quack!"
    
    def fly(self):
        return "Person flapping arms like wings!"

class Airplane:
    """Airplane class."""
    
    def quack(self):
        raise AttributeError("Airplanes can't quack!")
    
    def fly(self):
        return "Airplane flying with engines!"

# Duck typing function
def make_it_quack_and_fly(obj):
    """Make any object quack and fly if possible."""
    try:
        sound = obj.quack()
        print(f"Sound: {sound}")
    except AttributeError:
        print("This object can't quack!")
    
    try:
        flight = obj.fly()
        print(f"Flight: {flight}")
    except AttributeError:
        print("This object can't fly!")

# Using duck typing
print(f"\n=== Duck Typing Examples ===")
objects = [Duck(), Person(), Airplane()]

for obj in objects:
    print(f"\nTesting {obj.__class__.__name__}:")
    make_it_quack_and_fly(obj)

# Real-world example: Payment processors
class PaymentProcessor:
    """Base payment processor."""
    
    def process_payment(self, amount):
        """Process payment (to be overridden)."""
        raise NotImplementedError("Subclasses must implement process_payment")
    
    def get_payment_method(self):
        """Get payment method name."""
        return "Generic Payment"

class CreditCardProcessor(PaymentProcessor):
    """Credit card processor."""
    
    def __init__(self, card_number, expiry):
        self.card_number = card_number
        self.expiry = expiry
    
    def process_payment(self, amount):
        # Simulate credit card processing
        print(f"Processing ${amount:.2f} credit card payment...")
        print(f"Card ending in ...{self.card_number[-4:]}")
        print(f"Expires: {self.expiry}")
        return True, "Credit card payment successful"
    
    def get_payment_method(self):
        return "Credit Card"

class PayPalProcessor(PaymentProcessor):
    """PayPal processor."""
    
    def __init__(self, email):
        self.email = email
    
    def process_payment(self, amount):
        # Simulate PayPal processing
        print(f"Processing ${amount:.2f} PayPal payment...")
        print(f"PayPal account: {self.email}")
        return True, "PayPal payment successful"
    
    def get_payment_method(self):
        return "PayPal"

class BankTransferProcessor(PaymentProcessor):
    """Bank transfer processor."""
    
    def __init__(self, account_number, bank_name):
        self.account_number = account_number
        self.bank_name = bank_name
    
    def process_payment(self, amount):
        # Simulate bank transfer
        print(f"Processing ${amount:.2f} bank transfer...")
        print(f"Account: {self.account_number}")
        print(f"Bank: {self.bank_name}")
        return True, "Bank transfer successful"
    
    def get_payment_method(self):
        return "Bank Transfer"

# Polymorphic payment processing
def process_order_payment(processor, order_total):
    """Process order payment using any processor."""
    print(f"\nProcessing payment for order total: ${order_total:.2f}")
    print(f"Payment method: {processor.get_payment_method()}")
    
    success, message = processor.process_payment(order_total)
    
    if success:
        print(f"✓ {message}")
        return True
    else:
        print(f"✗ {message}")
        return False

# Using payment processors
print(f"\n=== Real-world: Payment Processing ===")
order_total = 299.99

processors = [
    CreditCardProcessor("1234567890123456", "12/25"),
    PayPalProcessor("user@example.com"),
    BankTransferProcessor("987654321", "First Bank")
]

for processor in processors:
    process_order_payment(processor, order_total)

# Real-world example: Notification systems
class NotificationService:
    """Base notification service."""
    
    def send_notification(self, recipient, message):
        """Send notification (to be overridden)."""
        raise NotImplementedError("Subclasses must implement send_notification")
    
    def get_service_name(self):
        """Get service name."""
        return "Generic Notification"

class EmailNotification(NotificationService):
    """Email notification service."""
    
    def send_notification(self, recipient, message):
        print(f"Sending email to {recipient}:")
        print(f"Subject: New Notification")
        print(f"Message: {message}")
        return True
    
    def get_service_name(self):
        return "Email"

class SMSNotification(NotificationService):
    """SMS notification service."""
    
    def send_notification(self, recipient, message):
        print(f"Sending SMS to {recipient}:")
        print(f"Message: {message}")
        return True
    
    def get_service_name(self):
        return "SMS"

class PushNotification(NotificationService):
    """Push notification service."""
    
    def send_notification(self, recipient, message):
        print(f"Sending push notification to {recipient}:")
        print(f"Message: {message}")
        return True
    
    def get_service_name(self):
        return "Push Notification"

# Polymorphic notification sending
def send_alert(notifier, user, alert_message):
    """Send alert using any notification service."""
    print(f"\nUsing {notifier.get_service_name()} service:")
    success = notifier.send_notification(user, alert_message)
    return success

# Using notification services
print(f"\n=== Real-world: Notification Systems ===")
user = "alice@example.com"
alert = "Your order has been shipped!"

notifiers = [
    EmailNotification(),
    SMSNotification(),
    PushNotification()
]

for notifier in notifiers:
    send_alert(notifier, user, alert)

# Real-world example: Data serializers
class DataSerializer:
    """Base data serializer."""
    
    def serialize(self, data):
        """Serialize data (to be overridden)."""
        raise NotImplementedError("Subclasses must implement serialize")
    
    def get_format_name(self):
        """Get format name."""
        return "Generic"

class JSONSerializer(DataSerializer):
    """JSON serializer."""
    
    def serialize(self, data):
        import json
        json_str = json.dumps(data, indent=2)
        print("JSON serialization:")
        print(json_str)
        return json_str
    
    def get_format_name(self):
        return "JSON"

class XMLSerializer(DataSerializer):
    """XML serializer."""
    
    def serialize(self, data):
        # Simple XML serialization
        xml_str = "<data>\n"
        for key, value in data.items():
            xml_str += f"  <{key}>{value}</{key}>\n"
        xml_str += "</data>"
        print("XML serialization:")
        print(xml_str)
        return xml_str
    
    def get_format_name(self):
        return "XML"

class CSVSerializer(DataSerializer):
    """CSV serializer."""
    
    def serialize(self, data):
        csv_str = ",".join(data.keys())
        csv_str += "\n"
        csv_str += ",".join(str(value) for value in data.values())
        print("CSV serialization:")
        print(csv_str)
        return csv_str
    
    def get_format_name(self):
        return "CSV"

# Polymorphic serialization
def export_data(serializer, data, filename):
    """Export data using any serializer."""
    print(f"\nExporting data using {serializer.get_format_name()} format:")
    serialized_data = serializer.serialize(data)
    
    # In real app, would save to file
    print(f"Would save to: {filename}")
    return serialized_data

# Using serializers
print(f"\n=== Real-world: Data Serialization ===")
sample_data = {
    "name": "Alice Johnson",
    "age": 30,
    "city": "New York",
    "email": "alice@example.com"
}

serializers = [
    JSONSerializer(),
    XMLSerializer(),
    CSVSerializer()
]

for serializer in serializers:
    export_data(serializer, sample_data, f"user_data.{serializer.get_format_name().lower()}")
