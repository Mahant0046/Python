"""
Calculator Project
==================

An advanced calculator application demonstrating arithmetic operations,
mathematical functions, and expression evaluation.
"""

import math
import re
from enum import Enum

class Operation(Enum):
    """Enumeration of calculator operations."""
    ADD = '+'
    SUBTRACT = '-'
    MULTIPLY = '*'
    DIVIDE = '/'
    POWER = '^'
    MODULO = '%'
    SQUARE_ROOT = '√'
    PERCENTAGE = '%'

class Calculator:
    """Advanced calculator with multiple operations."""
    
    def __init__(self):
        self.history = []
        self.memory = 0
    
    def add(self, a, b):
        """Add two numbers."""
        result = a + b
        self._add_to_history(f"{a} + {b} = {result}")
        return result
    
    def subtract(self, a, b):
        """Subtract second number from first."""
        result = a - b
        self._add_to_history(f"{a} - {b} = {result}")
        return result
    
    def multiply(self, a, b):
        """Multiply two numbers."""
        result = a * b
        self._add_to_history(f"{a} * {b} = {result}")
        return result
    
    def divide(self, a, b):
        """Divide first number by second."""
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        result = a / b
        self._add_to_history(f"{a} / {b} = {result}")
        return result
    
    def power(self, base, exponent):
        """Raise base to power of exponent."""
        result = base ** exponent
        self._add_to_history(f"{base} ^ {exponent} = {result}")
        return result
    
    def modulo(self, a, b):
        """Calculate remainder of division."""
        if b == 0:
            raise ZeroDivisionError("Cannot calculate modulo with zero")
        result = a % b
        self._add_to_history(f"{a} % {b} = {result}")
        return result
    
    def square_root(self, a):
        """Calculate square root."""
        if a < 0:
            raise ValueError("Cannot calculate square root of negative number")
        result = math.sqrt(a)
        self._add_to_history(f"√{a} = {result}")
        return result
    
    def percentage(self, a, b):
        """Calculate percentage of a relative to b."""
        if b == 0:
            raise ZeroDivisionError("Cannot calculate percentage with zero")
        result = (a / b) * 100
        self._add_to_history(f"({a} / {b}) * 100 = {result}%")
        return result
    
    def sin(self, angle_degrees):
        """Calculate sine of angle in degrees."""
        angle_radians = math.radians(angle_degrees)
        result = math.sin(angle_radians)
        self._add_to_history(f"sin({angle_degrees}°) = {result}")
        return result
    
    def cos(self, angle_degrees):
        """Calculate cosine of angle in degrees."""
        angle_radians = math.radians(angle_degrees)
        result = math.cos(angle_radians)
        self._add_to_history(f"cos({angle_degrees}°) = {result}")
        return result
    
    def tan(self, angle_degrees):
        """Calculate tangent of angle in degrees."""
        angle_radians = math.radians(angle_degrees)
        result = math.tan(angle_radians)
        self._add_to_history(f"tan({angle_degrees}°) = {result}")
        return result
    
    def log(self, a, base=10):
        """Calculate logarithm."""
        if a <= 0:
            raise ValueError("Cannot calculate logarithm of non-positive number")
        if base <= 0 or base == 1:
            raise ValueError("Invalid logarithm base")
        result = math.log(a, base)
        self._add_to_history(f"log_{base}({a}) = {result}")
        return result
    
    def natural_log(self, a):
        """Calculate natural logarithm."""
        if a <= 0:
            raise ValueError("Cannot calculate natural logarithm of non-positive number")
        result = math.log(a)
        self._add_to_history(f"ln({a}) = {result}")
        return result
    
    def factorial(self, n):
        """Calculate factorial."""
        if n < 0:
            raise ValueError("Factorial not defined for negative numbers")
        if n != int(n):
            raise ValueError("Factorial only defined for integers")
        result = math.factorial(int(n))
        self._add_to_history(f"{n}! = {result}")
        return result
    
    def absolute(self, a):
        """Calculate absolute value."""
        result = abs(a)
        self._add_to_history(f"|{a}| = {result}")
        return result
    
    def round_number(self, a, decimals=0):
        """Round number to specified decimals."""
        result = round(a, decimals)
        self._add_to_history(f"round({a}, {decimals}) = {result}")
        return result
    
    def _add_to_history(self, calculation):
        """Add calculation to history."""
        self.history.append(calculation)
        if len(self.history) > 100:  # Keep last 100 calculations
            self.history.pop(0)
    
    def get_history(self, limit=10):
        """Get calculation history."""
        return self.history[-limit:]
    
    def clear_history(self):
        """Clear calculation history."""
        self.history.clear()
        print("History cleared")
    
    def memory_store(self, value):
        """Store value in memory."""
        self.memory = value
        print(f"Stored {value} in memory")
    
    def memory_recall(self):
        """Recall value from memory."""
        return self.memory
    
    def memory_add(self, value):
        """Add value to memory."""
        self.memory += value
        print(f"Added {value} to memory. Memory: {self.memory}")
    
    def memory_clear(self):
        """Clear memory."""
        self.memory = 0
        print("Memory cleared")
    
    def evaluate_expression(self, expression):
        """Evaluate mathematical expression."""
        try:
            # Replace mathematical functions
            expr = expression.lower()
            expr = expr.replace('sqrt', 'math.sqrt')
            expr = expr.replace('sin', 'math.sin')
            expr = expr.replace('cos', 'math.cos')
            expr = expr.replace('tan', 'math.tan')
            expr = expr.replace('log', 'math.log10')
            expr = expr.replace('ln', 'math.log')
            expr = expr.replace('pi', str(math.pi))
            expr = expr.replace('e', str(math.e))
            expr = expr.replace('^', '**')
            
            # Evaluate expression
            result = eval(expr, {'math': math, '__builtins__': {}})
            self._add_to_history(f"{expression} = {result}")
            return result
            
        except Exception as e:
            raise ValueError(f"Invalid expression: {e}")

class ScientificCalculator(Calculator):
    """Scientific calculator with advanced functions."""
    
    def __init__(self):
        super().__init__()
        self.angle_mode = "degrees"  # degrees or radians
    
    def set_angle_mode(self, mode):
        """Set angle mode (degrees or radians)."""
        if mode.lower() in ['degrees', 'radians']:
            self.angle_mode = mode.lower()
            print(f"Angle mode set to {self.angle_mode}")
        else:
            print("Invalid angle mode. Use 'degrees' or 'radians'")
    
    def convert_to_radians(self, angle):
        """Convert angle to radians if in degrees mode."""
        if self.angle_mode == "degrees":
            return math.radians(angle)
        return angle
    
    def sin(self, angle):
        """Calculate sine with current angle mode."""
        angle_radians = self.convert_to_radians(angle)
        result = math.sin(angle_radians)
        mode_symbol = "°" if self.angle_mode == "degrees" else " rad"
        self._add_to_history(f"sin({angle}{mode_symbol}) = {result}")
        return result
    
    def cos(self, angle):
        """Calculate cosine with current angle mode."""
        angle_radians = self.convert_to_radians(angle)
        result = math.cos(angle_radians)
        mode_symbol = "°" if self.angle_mode == "degrees" else " rad"
        self._add_to_history(f"cos({angle}{mode_symbol}) = {result}")
        return result
    
    def tan(self, angle):
        """Calculate tangent with current angle mode."""
        angle_radians = self.convert_to_radians(angle)
        result = math.tan(angle_radians)
        mode_symbol = "°" if self.angle_mode == "degrees" else " rad"
        self._add_to_history(f"tan({angle}{mode_symbol}) = {result}")
        return result
    
    def asin(self, value):
        """Calculate arcsine."""
        if value < -1 or value > 1:
            raise ValueError("Value must be between -1 and 1")
        result = math.asin(value)
        if self.angle_mode == "degrees":
            result = math.degrees(result)
        mode_symbol = "°" if self.angle_mode == "degrees" else " rad"
        self._add_to_history(f"asin({value}) = {result}{mode_symbol}")
        return result
    
    def acos(self, value):
        """Calculate arccosine."""
        if value < -1 or value > 1:
            raise ValueError("Value must be between -1 and 1")
        result = math.acos(value)
        if self.angle_mode == "degrees":
            result = math.degrees(result)
        mode_symbol = "°" if self.angle_mode == "degrees" else " rad"
        self._add_to_history(f"acos({value}) = {result}{mode_symbol}")
        return result
    
    def atan(self, value):
        """Calculate arctangent."""
        result = math.atan(value)
        if self.angle_mode == "degrees":
            result = math.degrees(result)
        mode_symbol = "°" if self.angle_mode == "degrees" else " rad"
        self._add_to_history(f"atan({value}) = {result}{mode_symbol}")
        return result

class CalculatorCLI:
    """Command-line interface for calculator."""
    
    def __init__(self, use_scientific=False):
        self.calculator = ScientificCalculator() if use_scientific else Calculator()
        self.mode = "scientific" if use_scientific else "basic"
        self.commands = {
            'add': self.add_operation,
            'sub': self.subtract_operation,
            'mul': self.multiply_operation,
            'div': self.divide_operation,
            'pow': self.power_operation,
            'mod': self.modulo_operation,
            'sqrt': self.square_root_operation,
            'sin': self.sin_operation,
            'cos': self.cos_operation,
            'tan': self.tan_operation,
            'log': self.log_operation,
            'ln': self.natural_log_operation,
            'fact': self.factorial_operation,
            'abs': self.absolute_operation,
            'round': self.round_operation,
            'expr': self.evaluate_expression,
            'history': self.show_history,
            'memory': self.memory_operations,
            'clear': self.clear_operations,
            'help': self.show_help,
            'exit': self.exit_app
        }
    
    def add_operation(self):
        """Perform addition."""
        a = float(input("First number: "))
        b = float(input("Second number: "))
        result = self.calculator.add(a, b)
        print(f"Result: {result}")
    
    def subtract_operation(self):
        """Perform subtraction."""
        a = float(input("First number: "))
        b = float(input("Second number: "))
        result = self.calculator.subtract(a, b)
        print(f"Result: {result}")
    
    def multiply_operation(self):
        """Perform multiplication."""
        a = float(input("First number: "))
        b = float(input("Second number: "))
        result = self.calculator.multiply(a, b)
        print(f"Result: {result}")
    
    def divide_operation(self):
        """Perform division."""
        a = float(input("First number: "))
        b = float(input("Second number: "))
        try:
            result = self.calculator.divide(a, b)
            print(f"Result: {result}")
        except ZeroDivisionError as e:
            print(f"Error: {e}")
    
    def power_operation(self):
        """Calculate power."""
        base = float(input("Base: "))
        exponent = float(input("Exponent: "))
        result = self.calculator.power(base, exponent)
        print(f"Result: {result}")
    
    def modulo_operation(self):
        """Calculate modulo."""
        a = float(input("First number: "))
        b = float(input("Second number: "))
        try:
            result = self.calculator.modulo(a, b)
            print(f"Result: {result}")
        except ZeroDivisionError as e:
            print(f"Error: {e}")
    
    def square_root_operation(self):
        """Calculate square root."""
        a = float(input("Number: "))
        try:
            result = self.calculator.square_root(a)
            print(f"Result: {result}")
        except ValueError as e:
            print(f"Error: {e}")
    
    def sin_operation(self):
        """Calculate sine."""
        angle = float(input("Angle (degrees): "))
        result = self.calculator.sin(angle)
        print(f"Result: {result}")
    
    def cos_operation(self):
        """Calculate cosine."""
        angle = float(input("Angle (degrees): "))
        result = self.calculator.cos(angle)
        print(f"Result: {result}")
    
    def tan_operation(self):
        """Calculate tangent."""
        angle = float(input("Angle (degrees): "))
        result = self.calculator.tan(angle)
        print(f"Result: {result}")
    
    def log_operation(self):
        """Calculate logarithm."""
        a = float(input("Number: "))
        base = input("Base [10]: ")
        base = float(base) if base else 10
        try:
            result = self.calculator.log(a, base)
            print(f"Result: {result}")
        except ValueError as e:
            print(f"Error: {e}")
    
    def natural_log_operation(self):
        """Calculate natural logarithm."""
        a = float(input("Number: "))
        try:
            result = self.calculator.natural_log(a)
            print(f"Result: {result}")
        except ValueError as e:
            print(f"Error: {e}")
    
    def factorial_operation(self):
        """Calculate factorial."""
        n = float(input("Number: "))
        try:
            result = self.calculator.factorial(n)
            print(f"Result: {result}")
        except ValueError as e:
            print(f"Error: {e}")
    
    def absolute_operation(self):
        """Calculate absolute value."""
        a = float(input("Number: "))
        result = self.calculator.absolute(a)
        print(f"Result: {result}")
    
    def round_operation(self):
        """Round number."""
        a = float(input("Number: "))
        decimals = input("Decimals [0]: ")
        decimals = int(decimals) if decimals else 0
        result = self.calculator.round_number(a, decimals)
        print(f"Result: {result}")
    
    def evaluate_expression(self):
        """Evaluate mathematical expression."""
        expression = input("Enter expression: ").strip()
        try:
            result = self.calculator.evaluate_expression(expression)
            print(f"Result: {result}")
        except ValueError as e:
            print(f"Error: {e}")
    
    def show_history(self):
        """Show calculation history."""
        history = self.calculator.get_history()
        if not history:
            print("No calculation history")
            return
        
        print(f"\n=== Last {len(history)} Calculations ===")
        for i, calc in enumerate(history, 1):
            print(f"{i}. {calc}")
    
    def memory_operations(self):
        """Memory operations menu."""
        print("\n--- Memory Operations ---")
        print("1. Store value")
        print("2. Recall value")
        print("3. Add to memory")
        print("4. Clear memory")
        
        choice = input("Choice [1-4]: ").strip()
        
        if choice == '1':
            value = float(input("Value to store: "))
            self.calculator.memory_store(value)
        elif choice == '2':
            value = self.calculator.memory_recall()
            print(f"Memory value: {value}")
        elif choice == '3':
            value = float(input("Value to add: "))
            self.calculator.memory_add(value)
        elif choice == '4':
            self.calculator.memory_clear()
        else:
            print("Invalid choice")
    
    def clear_operations(self):
        """Clear operations menu."""
        print("\n--- Clear Operations ---")
        print("1. Clear history")
        print("2. Clear memory")
        print("3. Clear all")
        
        choice = input("Choice [1-3]: ").strip()
        
        if choice == '1':
            self.calculator.clear_history()
        elif choice == '2':
            self.calculator.memory_clear()
        elif choice == '3':
            self.calculator.clear_history()
            self.calculator.memory_clear()
        else:
            print("Invalid choice")
    
    def show_help(self):
        """Show help information."""
        print(f"\n=== {self.mode.capitalize()} Calculator Help ===")
        print("Available commands:")
        for cmd, desc in self.commands.items():
            if cmd != 'help':
                print(f"  {cmd:<10} - {desc.__doc__}")
        
        if self.mode == "scientific":
            print("\nScientific functions:")
            print("  sin, cos, tan - Trigonometric functions")
            print("  log, ln - Logarithmic functions")
            print("  fact - Factorial")
            print("  abs - Absolute value")
            print("  round - Round number")
            print("  expr - Evaluate expression")
    
    def exit_app(self):
        """Exit the application."""
        print("\nGoodbye!")
        return True
    
    def run(self):
        """Run the calculator application."""
        print(f"=== {self.mode.capitalize()} Calculator ===")
        print("Type 'help' for available commands")
        
        while True:
            try:
                command = input("\n> ").strip().lower()
                
                if command in self.commands:
                    should_exit = self.commands[command]()
                    if should_exit:
                        break
                else:
                    print(f"Unknown command: {command}")
                    print("Type 'help' for available commands")
            
            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                break
            except EOFError:
                print("\n\nGoodbye!")
                break

if __name__ == "__main__":
    # Run calculator demo
    print("=== Calculator Demo ===")
    calc = Calculator()
    
    # Basic operations
    print("\n--- Basic Operations ---")
    print(f"5 + 3 = {calc.add(5, 3)}")
    print(f"10 - 4 = {calc.subtract(10, 4)}")
    print(f"6 * 7 = {calc.multiply(6, 7)}")
    print(f"15 / 3 = {calc.divide(15, 3)}")
    print(f"2 ^ 8 = {calc.power(2, 8)}")
    print(f"17 % 5 = {calc.modulo(17, 5)}")
    print(f"√144 = {calc.square_root(144)}")
    
    # Advanced operations
    print("\n--- Advanced Operations ---")
    print(f"sin(30°) = {calc.sin(30):.4f}")
    print(f"cos(45°) = {calc.cos(45):.4f}")
    print(f"log10(100) = {calc.log(100, 10)}")
    print(f"ln(e) = {calc.natural_log(math.e):.4f}")
    print(f"5! = {calc.factorial(5)}")
    print(f"| -10 | = {calc.absolute(-10)}")
    print(f"round(3.14159, 2) = {calc.round_number(3.14159, 2)}")
    
    # Expression evaluation
    print("\n--- Expression Evaluation ---")
    print(f"2 + 3 * 4 = {calc.evaluate_expression('2 + 3 * 4')}")
    print(f"(2 + 3) * 4 = {calc.evaluate_expression('(2 + 3) * 4')}")
    print(f"sqrt(16) + sin(30) = {calc.evaluate_expression('sqrt(16) + sin(30)')}")
    
    # Memory operations
    print("\n--- Memory Operations ---")
    calc.memory_store(42)
    print(f"Memory recall: {calc.memory_recall()}")
    calc.memory_add(8)
    print(f"Memory after add: {calc.memory_recall()}")
    
    # History
    print("\n--- Calculation History ---")
    history = calc.get_history(5)
    for i, calc_str in enumerate(history, 1):
        print(f"{i}. {calc_str}")
    
    # Scientific calculator demo
    print("\n\n=== Scientific Calculator Demo ===")
    sci_calc = ScientificCalculator()
    sci_calc.set_angle_mode("degrees")
    print(f"sin(90°) = {sci_calc.sin(90):.4f}")
    
    sci_calc.set_angle_mode("radians")
    print(f"sin(π/2) = {sci_calc.sin(math.pi/2):.4f}")
    
    print(f"asin(0.5) = {sci_calc.asin(0.5):.2f}°")
    print(f"acos(0.5) = {sci_calc.acos(0.5):.2f}°")
    print(f"atan(1) = {sci_calc.atan(1):.2f}°")
