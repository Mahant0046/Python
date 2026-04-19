"""
Logical Operators
==================

Logical operators for combining boolean expressions.
Essential for complex conditional logic and decision making.
"""

# Basic logical operations
def basic_logical():
    """Demonstrate basic logical operations."""
    print("=== Basic Logical Operations ===")
    
    # Define boolean values
    x = True
    y = False
    
    print(f"x = {x}, y = {y}")
    print(f"x and y: {x and y}")  # Logical AND
    print(f"x or y: {x or y}")    # Logical OR
    print(f"not x: {not x}")      # Logical NOT
    
    # With expressions
    a = 5 > 3    # True
    b = 2 > 7    # False
    
    print(f"\na = {a}, b = {b}")
    print(f"a and b: {a and b}")  # False
    print(f"a or b: {a or b}")    # True
    print(f"not a: {not a}")      # False

# Short-circuit evaluation
def short_circuit():
    """Demonstrate short-circuit evaluation."""
    print("\n=== Short-Circuit Evaluation ===")
    
    # AND short-circuit
    def expensive_operation():
        print("Expensive operation executed!")
        return True
    
    # This won't execute expensive_operation due to short-circuit
    result = False and expensive_operation()
    print(f"False and expensive_operation(): {result}")
    
    # This will execute expensive_operation
    result = True and expensive_operation()
    print(f"True and expensive_operation(): {result}")
    
    # OR short-circuit
    # This won't execute expensive_operation due to short-circuit
    result = True or expensive_operation()
    print(f"True or expensive_operation(): {result}")
    
    # This will execute expensive_operation
    result = False or expensive_operation()
    print(f"False or expensive_operation(): {result}")

# Truth tables
def truth_tables():
    """Demonstrate logical truth tables."""
    print("\n=== Truth Tables ===")
    
    print("AND Truth Table:")
    print("A     B     A and B")
    print("---------------------")
    for a in [False, True]:
        for b in [False, True]:
            print(f"{a:5} {b:5} {a and b}")
    
    print("\nOR Truth Table:")
    print("A     B     A or B")
    print("--------------------")
    for a in [False, True]:
        for b in [False, True]:
            print(f"{a:5} {b:5} {a or b}")
    
    print("\nNOT Truth Table:")
    print("A     not A")
    print("-----------")
    for a in [False, True]:
        print(f"{a:5} {not a}")

# Complex logical expressions
def complex_expressions():
    """Demonstrate complex logical expressions."""
    print("\n=== Complex Logical Expressions ===")
    
    age = 25
    has_license = True
    has_insurance = True
    
    # Complex condition for car rental
    can_rent_car = age >= 21 and has_license and has_insurance
    print(f"Can rent car: {can_rent_car}")
    
    # Another complex condition
    is_student = True
    gpa = 3.5
    has_activities = False
    
    can_get_scholarship = (is_student and gpa >= 3.5) or has_activities
    print(f"Can get scholarship: {can_get_scholarship}")
    
    # Using parentheses for clarity
    score = 85
    attended = True
    project_done = False
    
    final_grade = (score >= 90 and attended) or (score >= 80 and project_done)
    print(f"Final grade status: {final_grade}")

# Real-world example: Access control system
class AccessControl:
    """Access control using logical operators."""
    
    def __init__(self):
        self.user_permissions = {}
        self.resource_requirements = {}
    
    def add_user(self, username, permissions):
        """Add user with permissions."""
        self.user_permissions[username] = permissions
        print(f"Added user {username} with permissions: {permissions}")
    
    def set_resource_requirement(self, resource, required_permissions):
        """Set permission requirements for resource."""
        self.resource_requirements[resource] = required_permissions
        print(f"Resource '{resource}' requires: {required_permissions}")
    
    def can_access(self, username, resource):
        """Check if user can access resource."""
        if username not in self.user_permissions:
            print(f"User {username} not found")
            return False
        
        if resource not in self.resource_requirements:
            print(f"Resource {resource} not found")
            return False
        
        user_perms = self.user_permissions[username]
        required_perms = self.resource_requirements[resource]
        
        # Check if user has all required permissions
        can_access = all(perm in user_perms for perm in required_perms)
        return can_access
    
    def check_multiple_resources(self, username, resources):
        """Check access to multiple resources."""
        results = {}
        for resource in resources:
            results[resource] = self.can_access(username, resource)
        return results

# Real-world example: Weather conditions
class WeatherAnalyzer:
    """Analyze weather conditions with logical operators."""
    
    def __init__(self):
        self.conditions = []
    
    def add_condition(self, temperature, humidity, wind_speed, precipitation):
        """Add weather condition."""
        condition = {
            'temperature': temperature,
            'humidity': humidity,
            'wind_speed': wind_speed,
            'precipitation': precipitation
        }
        self.conditions.append(condition)
        print(f"Added condition: {condition}")
    
    def is_good_weather(self, condition):
        """Check if weather is good for outdoor activities."""
        temp = condition['temperature']
        humidity = condition['humidity']
        wind = condition['wind_speed']
        precip = condition['precipitation']
        
        # Good weather: moderate temp, low humidity, low wind, no rain
        return (18 <= temp <= 25 and humidity < 60 and wind < 20 and precip == 0)
    
    def is_storm_warning(self, condition):
        """Check if storm warning needed."""
        temp = condition['temperature']
        wind = condition['wind_speed']
        precip = condition['precipitation']
        
        # Storm warning: extreme conditions
        return (temp < 0 or temp > 35) or wind > 50 or precip > 50
    
    def get_weather_advice(self, condition):
        """Get weather advice based on conditions."""
        temp = condition['temperature']
        humidity = condition['humidity']
        wind = condition['wind_speed']
        precip = condition['precipitation']
        
        advice = []
        
        # Temperature advice
        if temp < 10:
            advice.append("Wear warm clothes")
        elif temp > 30:
            advice.append("Stay hydrated and seek shade")
        
        # Humidity advice
        if humidity > 70:
            advice.append("High humidity - use dehumidifier")
        elif humidity < 30:
            advice.append("Low humidity - use humidifier")
        
        # Wind advice
        if wind > 30:
            advice.append("Strong winds - avoid outdoor activities")
        
        # Precipitation advice
        if precip > 0:
            if precip > 25:
                advice.append("Heavy rain - avoid travel")
            else:
                advice.append("Light rain - take umbrella")
        
        return advice if advice else ["Weather is pleasant"]
    
    def analyze_all_conditions(self):
        """Analyze all weather conditions."""
        print("\nWeather Analysis:")
        for i, condition in enumerate(self.conditions, 1):
            print(f"\nCondition {i}:")
            print(f"  Temperature: {condition['temperature']}°C")
            print(f"  Humidity: {condition['humidity']}%")
            print(f"  Wind Speed: {condition['wind_speed']} km/h")
            print(f"  Precipitation: {condition['precipitation']} mm")
            
            good_weather = self.is_good_weather(condition)
            storm_warning = self.is_storm_warning(condition)
            advice = self.get_weather_advice(condition)
            
            print(f"  Good for outdoors: {good_weather}")
            print(f"  Storm warning: {storm_warning}")
            print(f"  Advice: {', '.join(advice)}")

# Real-world example: Game character status
class GameCharacter:
    """Game character status using logical operators."""
    
    def __init__(self, name):
        self.name = name
        self.health = 100
        self.mana = 50
        self.stamina = 100
        self.inventory = []
        self.status_effects = []
    
    def take_damage(self, damage):
        """Character takes damage."""
        self.health -= damage
        if self.health < 0:
            self.health = 0
        print(f"{self.name} takes {damage} damage. Health: {self.health}")
    
    def use_mana(self, amount):
        """Character uses mana."""
        if self.mana >= amount:
            self.mana -= amount
            print(f"{self.name} uses {amount} mana. Mana: {self.mana}")
            return True
        else:
            print(f"{self.name} doesn't have enough mana!")
            return False
    
    def run(self, distance):
        """Character runs, consuming stamina."""
        stamina_cost = distance * 2
        if self.stamina >= stamina_cost:
            self.stamina -= stamina_cost
            print(f"{self.name} runs {distance} meters. Stamina: {self.stamina}")
            return True
        else:
            print(f"{self.name} is too tired to run!")
            return False
    
    def is_alive(self):
        """Check if character is alive."""
        return self.health > 0
    
    def can_cast_spell(self, spell_cost):
        """Check if character can cast spell."""
        return self.is_alive() and self.mana >= spell_cost
    
    def can_attack(self):
        """Check if character can attack."""
        return self.is_alive() and self.stamina >= 10
    
    def can_defend(self):
        """Check if character can defend."""
        return self.is_alive() and self.stamina >= 5
    
    def get_combat_status(self):
        """Get combat status summary."""
        return {
            'alive': self.is_alive(),
            'can_cast_spell': self.can_cast_spell(10),
            'can_attack': self.can_attack(),
            'can_defend': self.can_defend(),
            'health_percentage': (self.health / 100) * 100
        }
    
    def add_status_effect(self, effect):
        """Add status effect to character."""
        self.status_effects.append(effect)
        print(f"{self.name} affected by: {effect}")
    
    def has_status_effect(self, effect):
        """Check if character has specific status effect."""
        return effect in self.status_effects
    
    def is_incapacitated(self):
        """Check if character is incapacitated."""
        return (self.has_status_effect('stunned') or 
                self.has_status_effect('paralyzed') or 
                self.has_status_effect('sleeping') or 
                not self.is_alive())

if __name__ == "__main__":
    # Run basic examples
    basic_logical()
    short_circuit()
    truth_tables()
    complex_expressions()
    
    # Real-world examples
    print("\n=== Real-World Examples ===")
    
    # Access control
    print("\n--- Access Control System ---")
    access = AccessControl()
    
    # Add users
    access.add_user("alice", ["read", "write", "execute"])
    access.add_user("bob", ["read"])
    access.add_user("charlie", ["read", "write"])
    
    # Set resource requirements
    access.set_resource_requirement("database", ["read", "write"])
    access.set_resource_requirement("admin_panel", ["read", "write", "execute"])
    access.set_resource_requirement("reports", ["read"])
    
    # Test access
    resources = ["database", "admin_panel", "reports"]
    alice_access = access.check_multiple_resources("alice", resources)
    bob_access = access.check_multiple_resources("bob", resources)
    
    print(f"\nAlice's access: {alice_access}")
    print(f"Bob's access: {bob_access}")
    
    # Weather analyzer
    print("\n--- Weather Analyzer ---")
    weather = WeatherAnalyzer()
    
    # Add weather conditions
    weather.add_condition(22, 45, 15, 0)  # Good weather
    weather.add_condition(35, 80, 25, 0)  # Hot and humid
    weather.add_condition(5, 90, 60, 30)  # Stormy
    weather.add_condition(15, 25, 10, 5)  # Light rain
    
    weather.analyze_all_conditions()
    
    # Game character
    print("\n--- Game Character Status ---")
    hero = GameCharacter("Hero")
    
    # Simulate some actions
    hero.take_damage(20)
    hero.use_mana(15)
    hero.run(20)
    hero.add_status_effect("poisoned")
    
    status = hero.get_combat_status()
    print(f"\n{hero.name}'s combat status:")
    for key, value in status.items():
        print(f"  {key}: {value}")
    
    print(f"Is incapacitated: {hero.is_incapacitated()}")
