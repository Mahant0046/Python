"""
Comparison Operators
====================

Operators for comparing values and making decisions.
Essential for conditional logic and data validation.
"""

# Basic comparison operations
def basic_comparisons():
    """Demonstrate basic comparison operations."""
    print("=== Basic Comparisons ===")
    
    a = 10
    b = 20
    c = 10
    
    print(f"a = {a}, b = {b}, c = {c}")
    print(f"a == b: {a == b}")  # Equal
    print(f"a != b: {a != b}")  # Not equal
    print(f"a < b: {a < b}")    # Less than
    print(f"a <= b: {a <= b}")  # Less than or equal
    print(f"a > b: {a > b}")    # Greater than
    print(f"a >= b: {a >= b}")  # Greater than or equal
    print(f"a == c: {a == c}")  # Equal
    print(f"a <= c: {a <= c}")  # Less than or equal

# String comparisons
def string_comparisons():
    """Demonstrate string comparisons."""
    print("\n=== String Comparisons ===")
    
    str1 = "hello"
    str2 = "hello"
    str3 = "world"
    str4 = "Hello"
    
    print(f"str1 = '{str1}', str2 = '{str2}', str3 = '{str3}', str4 = '{str4}'")
    print(f"str1 == str2: {str1 == str2}")  # Case-sensitive equal
    print(f"str1 == str3: {str1 == str3}")  # Not equal
    print(f"str1 == str4: {str1 == str4}")  # Not equal (case-sensitive)
    print(f"str1.lower() == str4.lower(): {str1.lower() == str4.lower()}")  # Case-insensitive
    
    # Lexicographical comparison
    print(f"'apple' < 'banana': {'apple' < 'banana'}")  # True
    print(f"'zebra' > 'apple': {'zebra' > 'apple'}")  # True

# List comparisons
def list_comparisons():
    """Demonstrate list comparisons."""
    print("\n=== List Comparisons ===")
    
    list1 = [1, 2, 3]
    list2 = [1, 2, 3]
    list3 = [1, 2, 4]
    list4 = [1, 2]
    
    print(f"list1 = {list1}")
    print(f"list2 = {list2}")
    print(f"list3 = {list3}")
    print(f"list4 = {list4}")
    
    print(f"list1 == list2: {list1 == list2}")  # Equal
    print(f"list1 == list3: {list1 == list3}")  # Not equal
    print(f"list1 != list3: {list1 != list3}")  # Not equal
    print(f"list1 > list4: {list1 > list4}")  # True (longer list)
    print(f"list1 < list3: {list1 < list3}")  # True (lexicographical)

# Chained comparisons
def chained_comparisons():
    """Demonstrate chained comparisons."""
    print("\n=== Chained Comparisons ===")
    
    x = 5
    
    print(f"x = {x}")
    print(f"1 < x < 10: {1 < x < 10}")  # True
    print(f"0 <= x <= 5: {0 <= x <= 5}")  # True
    print(f"5 < x < 10: {5 < x < 10}")  # False
    
    # Equivalent to
    print(f"1 < x and x < 10: {1 < x and x < 10}")  # Same result

# Real-world example: Grade classification
class GradeClassifier:
    """Classify student grades."""
    
    def __init__(self):
        self.grades = []
    
    def add_grade(self, score):
        """Add a grade score."""
        if 0 <= score <= 100:
            self.grades.append(score)
            print(f"Added grade: {score}")
        else:
            print(f"Invalid grade: {score}. Must be between 0 and 100.")
    
    def classify_grade(self, score):
        """Classify a single grade."""
        if score >= 90:
            return "A"
        elif score >= 80:
            return "B"
        elif score >= 70:
            return "C"
        elif score >= 60:
            return "D"
        else:
            return "F"
    
    def get_grade_statistics(self):
        """Get grade statistics."""
        if not self.grades:
            return "No grades available"
        
        grade_counts = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}
        
        for grade in self.grades:
            letter = self.classify_grade(grade)
            grade_counts[letter] += 1
        
        return grade_counts
    
    def display_grades(self):
        """Display all grades with classifications."""
        print("\nGrade Report:")
        print("Score  | Grade")
        print("-------|------")
        for grade in self.grades:
            letter = self.classify_grade(grade)
            print(f"{grade:6} | {letter}")

# Real-world example: Password validator
class PasswordValidator:
    """Validate password strength."""
    
    def __init__(self):
        self.requirements = {
            "min_length": 8,
            "max_length": 20,
            "requires_uppercase": True,
            "requires_lowercase": True,
            "requires_digit": True,
            "requires_special": False
        }
    
    def validate_length(self, password):
        """Validate password length."""
        min_len = self.requirements["min_length"]
        max_len = self.requirements["max_length"]
        
        return min_len <= len(password) <= max_len
    
    def validate_complexity(self, password):
        """Validate password complexity."""
        has_upper = any(c.isupper() for c in password)
        has_lower = any(c.islower() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_special = any(not c.isalnum() for c in password)
        
        issues = []
        
        if self.requirements["requires_uppercase"] and not has_upper:
            issues.append("uppercase letter")
        if self.requirements["requires_lowercase"] and not has_lower:
            issues.append("lowercase letter")
        if self.requirements["requires_digit"] and not has_digit:
            issues.append("digit")
        if self.requirements["requires_special"] and not has_special:
            issues.append("special character")
        
        return issues
    
    def validate_password(self, password):
        """Validate complete password."""
        print(f"Validating password: {'*' * len(password)}")
        
        # Check length
        if not self.validate_length(password):
            min_len = self.requirements["min_length"]
            max_len = self.requirements["max_length"]
            print(f"❌ Length must be between {min_len} and {max_len} characters")
            return False
        
        # Check complexity
        issues = self.validate_complexity(password)
        if issues:
            print(f"❌ Missing: {', '.join(issues)}")
            return False
        
        print("✅ Password is valid!")
        return True
    
    def check_password_strength(self, password):
        """Check password strength level."""
        score = 0
        
        # Length score
        if len(password) >= 8:
            score += 1
        if len(password) >= 12:
            score += 1
        
        # Complexity score
        if any(c.isupper() for c in password):
            score += 1
        if any(c.islower() for c in password):
            score += 1
        if any(c.isdigit() for c in password):
            score += 1
        if any(not c.isalnum() for c in password):
            score += 1
        
        # Strength levels
        if score <= 2:
            return "Weak"
        elif score <= 4:
            return "Medium"
        else:
            return "Strong"

# Real-world example: Range checker
class RangeChecker:
    """Check if values are within specified ranges."""
    
    def __init__(self):
        self.ranges = {}
    
    def add_range(self, name, min_val, max_val):
        """Add a named range."""
        self.ranges[name] = {"min": min_val, "max": max_val}
        print(f"Added range '{name}': {min_val} to {max_val}")
    
    def is_in_range(self, value, range_name):
        """Check if value is in specified range."""
        if range_name not in self.ranges:
            print(f"Range '{range_name}' not found")
            return False
        
        range_info = self.ranges[range_name]
        return range_info["min"] <= value <= range_info["max"]
    
    def check_multiple_ranges(self, value):
        """Check value against all ranges."""
        results = {}
        for name, range_info in self.ranges.items():
            results[name] = range_info["min"] <= value <= range_info["max"]
        return results
    
    def display_ranges(self):
        """Display all defined ranges."""
        print("\nDefined Ranges:")
        for name, range_info in self.ranges.items():
            print(f"  {name}: {range_info['min']} to {range_info['max']}")

# Real-world example: Age verifier
class AgeVerifier:
    """Verify age for different purposes."""
    
    @staticmethod
    def is_adult(age):
        """Check if person is adult (18+)."""
        return age >= 18
    
    @staticmethod
    def is_senior(age):
        """Check if person is senior citizen (65+)."""
        return age >= 65
    
    @staticmethod
    def can_drive(age):
        """Check if person can drive (16+)."""
        return age >= 16
    
    @staticmethod
    def can_vote(age):
        """Check if person can vote (18+)."""
        return age >= 18
    
    @staticmethod
    def can_retire(age):
        """Check if person can retire (65+)."""
        return age >= 65
    
    @staticmethod
    def get_life_stage(age):
        """Get life stage based on age."""
        if age < 0:
            return "Invalid age"
        elif age < 13:
            return "Child"
        elif age < 20:
            return "Teenager"
        elif age < 35:
            return "Young Adult"
        elif age < 50:
            return "Adult"
        elif age < 65:
            return "Middle Age"
        else:
            return "Senior"
    
    @staticmethod
    def verify_age_for_activity(age, activity):
        """Verify age for specific activity."""
        age_requirements = {
            "drive": 16,
            "vote": 18,
            "drink": 21,
            "rent_car": 25,
            "retire": 65
        }
        
        if activity not in age_requirements:
            return f"Unknown activity: {activity}"
        
        required_age = age_requirements[activity]
        
        if age >= required_age:
            return f"✅ Can {activity} at age {age}"
        else:
            return f"❌ Cannot {activity}. Must be {required_age}+"

if __name__ == "__main__":
    # Run basic examples
    basic_comparisons()
    string_comparisons()
    list_comparisons()
    chained_comparisons()
    
    # Real-world examples
    print("\n=== Real-World Examples ===")
    
    # Grade classifier
    print("\n--- Grade Classifier ---")
    classifier = GradeClassifier()
    test_scores = [95, 82, 73, 61, 45, 88, 91]
    
    for score in test_scores:
        classifier.add_grade(score)
    
    classifier.display_grades()
    stats = classifier.get_grade_statistics()
    print(f"\nGrade Distribution: {stats}")
    
    # Password validator
    print("\n--- Password Validator ---")
    validator = PasswordValidator()
    
    test_passwords = [
        "weak",           # Too short
        "password123",    # No uppercase
        "PASSWORD123",    # No lowercase
        "Password",       # No digit
        "StrongPass123!", # Good password
    ]
    
    for password in test_passwords:
        is_valid = validator.validate_password(password)
        strength = validator.check_password_strength(password)
        print(f"Strength: {strength}")
        print()
    
    # Range checker
    print("\n--- Range Checker ---")
    checker = RangeChecker()
    checker.add_range("temperature", -50, 50)
    checker.add_range("humidity", 0, 100)
    checker.add_range("pressure", 900, 1100)
    
    test_values = [25, 75, 950]
    for value in test_values:
        results = checker.check_multiple_ranges(value)
        print(f"\nValue {value}:")
        for range_name, in_range in results.items():
            status = "✅" if in_range else "❌"
            print(f"  {status} {range_name}")
    
    # Age verifier
    print("\n--- Age Verifier ---")
    test_ages = [15, 18, 25, 45, 70]
    
    for age in test_ages:
        print(f"\nAge {age}:")
        print(f"  Life stage: {AgeVerifier.get_life_stage(age)}")
        print(f"  Can drive: {AgeVerifier.can_drive(age)}")
        print(f"  Can vote: {AgeVerifier.can_vote(age)}")
        print(f"  Is adult: {AgeVerifier.is_adult(age)}")
        print(f"  Can retire: {AgeVerifier.can_retire(age)}")
        
        # Test activities
        activities = ["drive", "vote", "drink", "rent_car", "retire"]
        for activity in activities:
            result = AgeVerifier.verify_age_for_activity(age, activity)
            print(f"  {result}")
