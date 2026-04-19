"""
Modules and Imports
==================

Python modules help organize code into reusable components.
This module covers module creation, imports, and best practices.

Topics Covered:
- Creating modules
- Import statements
- Module search path
- Relative imports
- Package structure
"""

# Standard library imports
import os
import sys
import math
from datetime import datetime, timedelta

# Import with alias
import json as json_handler
import collections as coll

# Specific imports
from pathlib import Path
from typing import List, Dict, Optional

# Module information
def show_module_info():
    """Show information about imported modules."""
    print("=== Module Information ===")
    print(f"Python version: {sys.version}")
    print(f"Platform: {sys.platform}")
    print(f"Current directory: {os.getcwd()}")
    print(f"Module search path:")
    for i, path in enumerate(sys.path[:3]):  # Show first 3 paths
        print(f"  {i+1}. {path}")

# Working with math module
def demonstrate_math():
    """Demonstrate math module usage."""
    print("\n=== Math Module Examples ===")
    
    numbers = [1, 4, 9, 16, 25]
    
    # Basic operations
    print(f"Square root of 16: {math.sqrt(16)}")
    print(f"Pi: {math.pi}")
    print(f"Euler's number: {math.e}")
    print(f"Factorial of 5: {math.factorial(5)}")
    
    # List operations
    print(f"Sum of {numbers}: {sum(numbers)}")
    print(f"Maximum of {numbers}: {max(numbers)}")
    print(f"Minimum of {numbers}: {min(numbers)}")
    
    # Statistical operations
    print(f"Mean of {numbers}: {sum(numbers)/len(numbers):.2f}")

# Working with datetime module
def demonstrate_datetime():
    """Demonstrate datetime module usage."""
    print("\n=== Datetime Module Examples ===")
    
    now = datetime.now()
    print(f"Current time: {now}")
    print(f"Formatted: {now.strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Date arithmetic
    tomorrow = now + timedelta(days=1)
    last_week = now - timedelta(weeks=1)
    
    print(f"Tomorrow: {tomorrow.strftime('%Y-%m-%d')}")
    print(f"Last week: {last_week.strftime('%Y-%m-%d')}")
    
    # Create specific date
    birthday = datetime(1990, 6, 15)
    age = now - birthday
    print(f"Age: {age.days // 365} years")

# Working with os module
def demonstrate_os():
    """Demonstrate os module usage."""
    print("\n=== OS Module Examples ===")
    
    # File system operations
    print(f"Current directory: {os.getcwd()}")
    print(f"Home directory: {os.path.expanduser('~')}")
    
    # List files in current directory
    files = os.listdir('.')
    print(f"Files in current directory: {len(files)}")
    
    # Environment variables
    print(f"PATH environment variable exists: {'PATH' in os.environ}")
    
    # Path operations
    current_path = os.path.abspath(__file__)
    print(f"Current file path: {current_path}")
    print(f"File name: {os.path.basename(current_path)}")
    print(f"Directory: {os.path.dirname(current_path)}")

# Working with pathlib
def demonstrate_pathlib():
    """Demonstrate pathlib module usage."""
    print("\n=== Pathlib Module Examples ===")
    
    # Create Path objects
    current_dir = Path.cwd()
    current_file = Path(__file__)
    
    print(f"Current directory: {current_dir}")
    print(f"Current file: {current_file}")
    
    # Path operations
    parent_dir = current_file.parent
    file_name = current_file.name
    file_stem = current_file.stem  # Without extension
    
    print(f"Parent directory: {parent_dir}")
    print(f"File name: {file_name}")
    print(f"File stem: {file_stem}")
    
    # Check if path exists
    print(f"Current file exists: {current_file.exists()}")
    print(f"Current file is file: {current_file.is_file()}")
    print(f"Current directory is directory: {current_dir.is_dir()}")
    
    # Create paths
    new_dir = current_dir / "test_folder"
    new_file = new_dir / "test.txt"
    
    print(f"New directory path: {new_dir}")
    print(f"New file path: {new_file}")

# Working with collections
def demonstrate_collections():
    """Demonstrate collections module usage."""
    print("\n=== Collections Module Examples ===")
    
    # Counter
    from collections import Counter
    words = ["apple", "banana", "apple", "orange", "banana", "apple"]
    word_count = Counter(words)
    print(f"Word count: {word_count}")
    print(f"Most common: {word_count.most_common(2)}")
    
    # defaultdict
    from collections import defaultdict
    grade_dict = defaultdict(list)
    grades = [("Alice", 85), ("Bob", 92), ("Alice", 90), ("Bob", 88)]
    
    for name, grade in grades:
        grade_dict[name].append(grade)
    
    print(f"Grades by student: {dict(grade_dict)}")
    
    # namedtuple
    from collections import namedtuple
    Point = namedtuple('Point', ['x', 'y'])
    p1 = Point(10, 20)
    p2 = Point(5, 15)
    
    print(f"Point 1: {p1}")
    print(f"Point 2: {p2}")
    print(f"Distance: {math.sqrt((p2.x - p1.x)**2 + (p2.y - p1.y)**2):.2f}")

# Working with json
def demonstrate_json():
    """Demonstrate json module usage."""
    print("\n=== JSON Module Examples ===")
    
    # Python dict to JSON
    data = {
        "name": "Alice",
        "age": 30,
        "skills": ["Python", "JavaScript", "SQL"],
        "active": True
    }
    
    json_string = json_handler.dumps(data, indent=2)
    print(f"JSON string:\n{json_string}")
    
    # JSON to Python dict
    parsed_data = json_handler.loads(json_string)
    print(f"Parsed data: {parsed_data}")
    print(f"Name: {parsed_data['name']}")
    print(f"Skills: {parsed_data['skills']}")

# Custom module functions
def calculate_statistics(numbers: List[float]) -> Dict[str, float]:
    """Calculate statistics for a list of numbers."""
    if not numbers:
        return {"count": 0, "mean": 0, "min": 0, "max": 0}
    
    return {
        "count": len(numbers),
        "mean": sum(numbers) / len(numbers),
        "min": min(numbers),
        "max": max(numbers),
        "sum": sum(numbers)
    }

def format_file_size(size_bytes: int) -> str:
    """Format file size in human-readable format."""
    if size_bytes == 0:
        return "0 B"
    
    size_names = ["B", "KB", "MB", "GB", "TB"]
    i = 0
    size = float(size_bytes)
    
    while size >= 1024.0 and i < len(size_names) - 1:
        size /= 1024.0
        i += 1
    
    return f"{size:.1f} {size_names[i]}"

def get_system_info() -> Dict[str, str]:
    """Get system information."""
    return {
        "platform": sys.platform,
        "python_version": sys.version.split()[0],
        "executable": sys.executable,
        "cwd": os.getcwd(),
        "home": os.path.expanduser('~')
    }

# Real-world example: File analyzer
class FileAnalyzer:
    """Analyze files in a directory."""
    
    def __init__(self, directory: str):
        self.directory = Path(directory)
        self.stats = {}
    
    def analyze(self) -> Dict[str, any]:
        """Analyze directory and return statistics."""
        if not self.directory.exists():
            return {"error": "Directory does not exist"}
        
        files = list(self.directory.rglob('*'))
        file_count = 0
        total_size = 0
        file_types = Counter()
        
        for file_path in files:
            if file_path.is_file():
                file_count += 1
                size = file_path.stat().st_size
                total_size += size
                
                # Get file extension
                ext = file_path.suffix.lower()
                if ext:
                    file_types[ext] += 1
        
        self.stats = {
            "directory": str(self.directory),
            "total_files": file_count,
            "total_size": format_file_size(total_size),
            "file_types": dict(file_types.most_common(5)),
            "analyzed_at": datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        return self.stats
    
    def print_report(self):
        """Print analysis report."""
        if not self.stats:
            print("No analysis data available. Run analyze() first.")
            return
        
        print("\n=== File Analysis Report ===")
        print(f"Directory: {self.stats['directory']}")
        print(f"Total files: {self.stats['total_files']}")
        print(f"Total size: {self.stats['total_size']}")
        print(f"Analyzed at: {self.stats['analyzed_at']}")
        
        if self.stats['file_types']:
            print("\nTop file types:")
            for ext, count in self.stats['file_types'].items():
                print(f"  {ext}: {count} files")

# Real-world example: Configuration manager
class ConfigManager:
    """Manage configuration from JSON file."""
    
    def __init__(self, config_file: str = "config.json"):
        self.config_file = Path(config_file)
        self.config = {}
    
    def load_config(self) -> bool:
        """Load configuration from file."""
        try:
            if self.config_file.exists():
                with open(self.config_file, 'r') as f:
                    self.config = json_handler.load(f)
                return True
            else:
                # Create default config
                self.config = {
                    "app_name": "MyApp",
                    "version": "1.0.0",
                    "debug": False,
                    "max_connections": 10
                }
                self.save_config()
                return True
        except Exception as e:
            print(f"Error loading config: {e}")
            return False
    
    def save_config(self) -> bool:
        """Save configuration to file."""
        try:
            with open(self.config_file, 'w') as f:
                json_handler.dump(self.config, f, indent=2)
            return True
        except Exception as e:
            print(f"Error saving config: {e}")
            return False
    
    def get(self, key: str, default=None):
        """Get configuration value."""
        return self.config.get(key, default)
    
    def set(self, key: str, value):
        """Set configuration value."""
        self.config[key] = value
        self.save_config()

# Main demonstration
def main():
    """Demonstrate module usage."""
    print("Modules and Imports Examples")
    
    # Show module information
    show_module_info()
    
    # Demonstrate various modules
    demonstrate_math()
    demonstrate_datetime()
    demonstrate_os()
    demonstrate_pathlib()
    demonstrate_collections()
    demonstrate_json()
    
    # Custom functions
    print("\n=== Custom Functions ===")
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    stats = calculate_statistics(numbers)
    print(f"Statistics for {numbers}: {stats}")
    
    file_size = 1048576  # 1 MB
    print(f"File size: {file_size} bytes = {format_file_size(file_size)}")
    
    system_info = get_system_info()
    print(f"System info: {system_info}")
    
    # Real-world examples
    print("\n=== Real-world Examples ===")
    
    # File analyzer
    analyzer = FileAnalyzer('.')
    analyzer.analyze()
    analyzer.print_report()
    
    # Configuration manager
    config = ConfigManager()
    config.load_config()
    print(f"\nApp name: {config.get('app_name')}")
    print(f"Version: {config.get('version')}")
    config.set('debug', True)
    
    # Cleanup
    if Path('config.json').exists():
        Path('config.json').unlink()

if __name__ == "__main__":
    main()
