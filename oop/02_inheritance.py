"""
Inheritance
===========

Object-Oriented Programming inheritance concepts.
Inheritance allows classes to inherit attributes and methods from parent classes.
"""

# Basic inheritance
class Animal:
    """Base Animal class."""
    
    def __init__(self, name, species):
        """Initialize animal."""
        self.name = name
        self.species = species
        self.age = 0
    
    def make_sound(self):
        """Make animal sound."""
        return f"{self.species} makes a sound"
    
    def eat(self):
        """Animal eating behavior."""
        return f"{self.name} is eating"
    
    def sleep(self):
        """Animal sleeping behavior."""
        return f"{self.name} is sleeping"
    
    def celebrate_birthday(self):
        """Increase age by 1."""
        self.age += 1
        print(f"Happy birthday {self.name}! Now {self.age} years old.")

# Child class inheriting from Animal
class Dog(Animal):
    """Dog class inheriting from Animal."""
    
    def __init__(self, name, breed):
        """Initialize dog."""
        super().__init__(name, "Dog")
        self.breed = breed
    
    def make_sound(self):
        """Override make_sound for dog."""
        return f"{self.name} barks: Woof! Woof!"
    
    def fetch(self):
        """Dog-specific behavior."""
        return f"{self.name} is fetching the ball"
    
    def wag_tail(self):
        """Dog-specific behavior."""
        return f"{self.name} is wagging tail"

# Another child class
class Cat(Animal):
    """Cat class inheriting from Animal."""
    
    def __init__(self, name, color):
        """Initialize cat."""
        super().__init__(name, "Cat")
        self.color = color
    
    def make_sound(self):
        """Override make_sound for cat."""
        return f"{self.name} meows: Meow! Meow!"
    
    def purr(self):
        """Cat-specific behavior."""
        return f"{self.name} is purring"
    
    def climb(self):
        """Cat-specific behavior."""
        return f"{self.name} is climbing"

# Multiple inheritance
class Flyable:
    """Mixin class for flying ability."""
    
    def fly(self):
        """Fly behavior."""
        return f"{self.name} is flying"
    
    def take_off(self):
        """Take off behavior."""
        return f"{self.name} is taking off"
    
    def land(self):
        """Land behavior."""
        return f"{self.name} is landing"

class Swimmable:
    """Mixin class for swimming ability."""
    
    def swim(self):
        """Swim behavior."""
        return f"{self.name} is swimming"
    
    def dive(self):
        """Dive behavior."""
        return f"{self.name} is diving"
    
    def surface(self):
        """Surface behavior."""
        return f"{self.name} is surfacing"

class Duck(Animal, Flyable, Swimmable):
    """Duck class with multiple inheritance."""
    
    def __init__(self, name):
        """Initialize duck."""
        super().__init__(name, "Duck")
    
    def make_sound(self):
        """Override make_sound for duck."""
        return f"{self.name} quacks: Quack! Quack!"
    
    def migrate(self):
        """Duck-specific behavior."""
        return f"{self.name} is migrating south for winter"

# Method Resolution Order (MRO)
class A:
    """Class A for MRO demonstration."""
    
    def method(self):
        return "Method from A"

class B(A):
    """Class B inheriting from A."""
    
    def method(self):
        return "Method from B"

class C(A):
    """Class C inheriting from A."""
    
    def method(self):
        return "Method from C"

class D(B, C):
    """Class D with multiple inheritance."""
    
    def method(self):
        return "Method from D"

# Abstract base classes
from abc import ABC, abstractmethod

class Shape(ABC):
    """Abstract base class for shapes."""
    
    def __init__(self, color="black"):
        """Initialize shape."""
        self.color = color
    
    @abstractmethod
    def area(self):
        """Calculate area - must be implemented by subclasses."""
        pass
    
    @abstractmethod
    def perimeter(self):
        """Calculate perimeter - must be implemented by subclasses."""
        pass
    
    def describe(self):
        """Describe shape."""
        return f"{self.color} shape with area {self.area():.2f}"

class Rectangle(Shape):
    """Rectangle class inheriting from Shape."""
    
    def __init__(self, width, height, color="blue"):
        """Initialize rectangle."""
        super().__init__(color)
        self.width = width
        self.height = height
    
    def area(self):
        """Calculate rectangle area."""
        return self.width * self.height
    
    def perimeter(self):
        """Calculate rectangle perimeter."""
        return 2 * (self.width + self.height)

class Circle(Shape):
    """Circle class inheriting from Shape."""
    
    def __init__(self, radius, color="red"):
        """Initialize circle."""
        super().__init__(color)
        self.radius = radius
    
    def area(self):
        """Calculate circle area."""
        import math
        return math.pi * self.radius ** 2
    
    def perimeter(self):
        """Calculate circle perimeter."""
        import math
        return 2 * math.pi * self.radius

# Real-world example: Employee hierarchy
class Employee:
    """Base employee class."""
    
    def __init__(self, employee_id, name, department, salary):
        """Initialize employee."""
        self.employee_id = employee_id
        self.name = name
        self.department = department
        self.salary = salary
        self.years_of_service = 0
    
    def work(self):
        """Employee working."""
        return f"{self.name} is working in {self.department}"
    
    def get_annual_salary(self):
        """Get annual salary."""
        return self.salary * 12
    
    def give_raise(self, percentage):
        """Give raise to employee."""
        self.salary *= (1 + percentage / 100)
        print(f"{self.name} received {percentage}% raise. New salary: ${self.salary:.2f}")
    
    def add_year_of_service(self):
        """Add year of service."""
        self.years_of_service += 1
    
    def get_bonus(self):
        """Calculate bonus based on years of service."""
        if self.years_of_service < 1:
            return 0
        elif self.years_of_service < 5:
            return self.salary * 0.05
        elif self.years_of_service < 10:
            return self.salary * 0.10
        else:
            return self.salary * 0.15

class Manager(Employee):
    """Manager class inheriting from Employee."""
    
    def __init__(self, employee_id, name, department, salary, team_size):
        """Initialize manager."""
        super().__init__(employee_id, name, department, salary)
        self.team_size = team_size
        self.managed_employees = []
    
    def manage_team(self):
        """Manage team."""
        return f"{self.name} is managing {self.team_size} employees"
    
    def add_employee(self, employee):
        """Add employee to team."""
        self.managed_employees.append(employee)
        print(f"{employee.name} added to {self.name}'s team")
    
    def conduct_meeting(self):
        """Conduct team meeting."""
        return f"{self.name} is conducting a team meeting"
    
    def get_bonus(self):
        """Override bonus calculation for managers."""
        base_bonus = super().get_bonus()
        management_bonus = self.salary * 0.10 * (self.team_size / 10)
        return base_bonus + management_bonus

class Developer(Employee):
    """Developer class inheriting from Employee."""
    
    def __init__(self, employee_id, name, department, salary, programming_languages):
        """Initialize developer."""
        super().__init__(employee_id, name, department, salary)
        self.programming_languages = programming_languages
        self.projects_completed = 0
    
    def code(self, project):
        """Developer coding."""
        return f"{self.name} is coding {project} using {self.programming_languages[0]}"
    
    def debug(self, issue):
        """Debug code."""
        return f"{self.name} is debugging: {issue}"
    
    def complete_project(self):
        """Complete a project."""
        self.projects_completed += 1
        print(f"{self.name} completed a project. Total: {self.projects_completed}")
    
    def get_bonus(self):
        """Override bonus calculation for developers."""
        base_bonus = super().get_bonus()
        performance_bonus = self.projects_completed * self.salary * 0.02
        return base_bonus + performance_bonus

# Real-world example: Vehicle hierarchy
class Vehicle:
    """Base vehicle class."""
    
    def __init__(self, make, model, year, weight):
        """Initialize vehicle."""
        self.make = make
        self.model = model
        self.year = year
        self.weight = weight
        self.speed = 0
        self.is_running = False
    
    def start_engine(self):
        """Start engine."""
        self.is_running = True
        return f"{self.year} {self.make} {self.model} engine started"
    
    def stop_engine(self):
        """Stop engine."""
        self.is_running = False
        self.speed = 0
        return f"{self.make} {self.model} engine stopped"
    
    def accelerate(self, amount):
        """Accelerate vehicle."""
        if self.is_running:
            self.speed += amount
            return f"Accelerating to {self.speed} mph"
        return "Engine is not running"
    
    def brake(self, amount):
        """Brake vehicle."""
        self.speed = max(0, self.speed - amount)
        return f"Braking to {self.speed} mph"
    
    def get_fuel_efficiency(self):
        """Get fuel efficiency - to be overridden."""
        return "Fuel efficiency not specified"

class Car(Vehicle):
    """Car class inheriting from Vehicle."""
    
    def __init__(self, make, model, year, weight, doors, fuel_type):
        """Initialize car."""
        super().__init__(make, model, year, weight)
        self.doors = doors
        self.fuel_type = fuel_type
        self.fuel_level = 100
    
    def honk(self):
        """Honk horn."""
        return "Beep! Beep!"
    
    def open_trunk(self):
        """Open trunk."""
        return "Trunk opened"
    
    def get_fuel_efficiency(self):
        """Calculate car fuel efficiency."""
        if self.fuel_type == "electric":
            return f"{100 / (self.weight / 1000):.1f} kWh/100km"
        else:
            return f"{30 / (self.weight / 1000):.1f} L/100km"

class Motorcycle(Vehicle):
    """Motorcycle class inheriting from Vehicle."""
    
    def __init__(self, make, model, year, weight, engine_cc):
        """Initialize motorcycle."""
        super().__init__(make, model, year, weight)
        self.engine_cc = engine_cc
        self.has_sidecar = False
    
    def wheelie(self):
        """Do a wheelie."""
        if self.speed > 20:
            return f"{self.make} {self.model} does a wheelie!"
        return "Too slow for a wheelie"
    
    def attach_sidecar(self):
        """Attach sidecar."""
        self.has_sidecar = True
        return "Sidecar attached"
    
    def get_fuel_efficiency(self):
        """Calculate motorcycle fuel efficiency."""
        return f"{45 / (self.engine_cc / 100):.1f} L/100km"

class Truck(Vehicle):
    """Truck class inheriting from Vehicle."""
    
    def __init__(self, make, model, year, weight, cargo_capacity):
        """Initialize truck."""
        super().__init__(make, model, year, weight)
        self.cargo_capacity = cargo_capacity
        self.cargo_weight = 0
        self.has_trailer = False
    
    def load_cargo(self, weight):
        """Load cargo."""
        if self.cargo_weight + weight <= self.cargo_capacity:
            self.cargo_weight += weight
            return f"Loaded {weight} kg. Total: {self.cargo_weight} kg"
        return f"Cannot load {weight} kg. Exceeds capacity by {self.cargo_weight + weight - self.cargo_capacity} kg"
    
    def unload_cargo(self, weight):
        """Unload cargo."""
        if weight <= self.cargo_weight:
            self.cargo_weight -= weight
            return f"Unloaded {weight} kg. Remaining: {self.cargo_weight} kg"
        return f"Cannot unload {weight} kg. Only {self.cargo_weight} kg available"
    
    def attach_trailer(self):
        """Attach trailer."""
        self.has_trailer = True
        return "Trailer attached"
    
    def get_fuel_efficiency(self):
        """Calculate truck fuel efficiency."""
        base_efficiency = 15 / (self.weight / 1000)
        if self.has_trailer:
            base_efficiency *= 0.8
        return f"{base_efficiency:.1f} L/100km"

if __name__ == "__main__":
    # Test basic inheritance
    print("=== Basic Inheritance Examples ===")
    
    # Animal hierarchy
    print("\n--- Animal Hierarchy ---")
    dog = Dog("Buddy", "Golden Retriever")
    cat = Cat("Whiskers", "Orange")
    duck = Duck("Donald")
    
    print(dog.make_sound())
    print(dog.fetch())
    print(cat.make_sound())
    print(cat.purr())
    print(duck.make_sound())
    print(duck.fly())
    print(duck.swim())
    
    # MRO demonstration
    print("\n--- Method Resolution Order ---")
    d = D()
    print(f"D.method(): {d.method()}")
    print(f"D MRO: {[cls.__name__ for cls in D.__mro__]}")
    
    # Abstract classes
    print("\n--- Abstract Base Classes ---")
    rectangle = Rectangle(5, 3, "blue")
    circle = Circle(2, "red")
    
    print(f"Rectangle area: {rectangle.area()}")
    print(f"Rectangle perimeter: {rectangle.perimeter()}")
    print(f"Circle area: {circle.area():.2f}")
    print(f"Circle perimeter: {circle.perimeter():.2f}")
    
    # Real-world examples
    print("\n=== Real-World Examples ===")
    
    # Employee hierarchy
    print("\n--- Employee Hierarchy ---")
    manager = Manager("M001", "Alice Smith", "Engineering", 8000, 5)
    developer = Developer("D001", "Bob Johnson", "Engineering", 6000, ["Python", "JavaScript"])
    
    print(manager.work())
    print(manager.manage_team())
    manager.add_employee(developer)
    
    print(developer.work())
    print(developer.code("Web Application"))
    developer.complete_project()
    developer.complete_project()
    
    print(f"Manager bonus: ${manager.get_bonus():.2f}")
    print(f"Developer bonus: ${developer.get_bonus():.2f}")
    
    # Vehicle hierarchy
    print("\n--- Vehicle Hierarchy ---")
    car = Car("Toyota", "Camry", 2020, 1500, 4, "gasoline")
    motorcycle = Motorcycle("Harley", "Street Glide", 2021, 300, 1746)
    truck = Truck("Ford", "F-150", 2019, 2000, 1000)
    
    print(car.start_engine())
    print(car.accelerate(50))
    print(car.honk())
    print(car.get_fuel_efficiency())
    
    print(motorcycle.start_engine())
    print(motorcycle.accelerate(60))
    print(motorcycle.wheelie())
    print(motorcycle.get_fuel_efficiency())
    
    print(truck.start_engine())
    print(truck.load_cargo(500))
    print(truck.load_cargo(600))  # Should fail
    print(truck.attach_trailer())
    print(truck.get_fuel_efficiency())
