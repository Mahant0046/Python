"""
File Operations
===============

Basic file operations in Python.
Reading, writing, and managing files is essential for data persistence.
"""

# Reading files
def read_file_example():
    """Demonstrate reading files."""
    print("=== Reading Files ===")
    
    # Create a sample file
    content = "Hello, World!\nThis is a sample file.\nPython file handling is fun!"
    
    with open("sample.txt", "w") as file:
        file.write(content)
    
    # Read entire file
    with open("sample.txt", "r") as file:
        entire_content = file.read()
        print("Entire file content:")
        print(entire_content)
    
    # Read line by line
    with open("sample.txt", "r") as file:
        print("\nReading line by line:")
        for line_num, line in enumerate(file, 1):
            print(f"Line {line_num}: {line.strip()}")
    
    # Read all lines at once
    with open("sample.txt", "r") as file:
        lines = file.readlines()
        print(f"\nAll lines: {lines}")

# Writing files
def write_file_example():
    """Demonstrate writing files."""
    print("\n=== Writing Files ===")
    
    # Write to file (overwrites existing)
    with open("output.txt", "w") as file:
        file.write("This is line 1\n")
        file.write("This is line 2\n")
        file.write("This is line3\n")
    
    # Append to file
    with open("output.txt", "a") as file:
        file.write("This line was appended\n")
    
    # Write multiple lines
    lines = ["Line A", "Line B", "Line C"]
    with open("output_lines.txt", "w") as file:
        file.writelines(f"{line}\n" for line in lines)
    
    print("Files created: output.txt, output_lines.txt")

# File modes and options
def file_modes_example():
    """Demonstrate different file modes."""
    print("\n=== File Modes ===")
    
    # Binary mode
    data = b"Binary data: \x00\x01\x02\x03"
    with open("binary.dat", "wb") as file:
        file.write(data)
    
    with open("binary.dat", "rb") as file:
        binary_content = file.read()
        print(f"Binary content: {binary_content}")
    
    # Read and write mode
    with open("readwrite.txt", "w+") as file:
        file.write("Initial content")
        file.seek(0)  # Go back to beginning
        content = file.read()
        print(f"Read-write content: {content}")

# File paths and directories
import os

def file_paths_example():
    """Demonstrate file path operations."""
    print("\n=== File Paths ===")
    
    # Current directory
    current_dir = os.getcwd()
    print(f"Current directory: {current_dir}")
    
    # Create directory
    new_dir = "test_directory"
    if not os.path.exists(new_dir):
        os.makedirs(new_dir)
        print(f"Created directory: {new_dir}")
    
    # File operations
    file_path = os.path.join(new_dir, "test_file.txt")
    with open(file_path, "w") as file:
        file.write("File in subdirectory")
    
    # Check if file exists
    if os.path.exists(file_path):
        print(f"File exists: {file_path}")
    
    # Get file info
    if os.path.isfile(file_path):
        size = os.path.getsize(file_path)
        print(f"File size: {size} bytes")

# Real-world example: Log file manager
class LogManager:
    """Simple log file manager."""
    
    def __init__(self, log_file="app.log"):
        self.log_file = log_file
        self.log_levels = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
    
    def log(self, level, message):
        """Log a message with level."""
        if level not in self.log_levels:
            level = "INFO"
        
        import datetime
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        log_entry = f"[{timestamp}] {level}: {message}\n"
        
        with open(self.log_file, "a") as file:
            file.write(log_entry)
    
    def debug(self, message):
        """Log debug message."""
        self.log("DEBUG", message)
    
    def info(self, message):
        """Log info message."""
        self.log("INFO", message)
    
    def warning(self, message):
        """Log warning message."""
        self.log("WARNING", message)
    
    def error(self, message):
        """Log error message."""
        self.log("ERROR", message)
    
    def critical(self, message):
        """Log critical message."""
        self.log("CRITICAL", message)
    
    def read_logs(self, level_filter=None):
        """Read log entries with optional level filter."""
        if not os.path.exists(self.log_file):
            return "No log file found"
        
        with open(self.log_file, "r") as file:
            lines = file.readlines()
        
        if level_filter:
            filtered_lines = [
                line for line in lines 
                if level_filter in line
            ]
            return filtered_lines
        
        return lines
    
    def clear_logs(self):
        """Clear the log file."""
        with open(self.log_file, "w") as file:
            file.write("")
        print("Log file cleared")

# Real-world example: Configuration file handler
class ConfigHandler:
    """Simple configuration file handler."""
    
    def __init__(self, config_file="config.ini"):
        self.config_file = config_file
        self.config = {}
        self.load_config()
    
    def load_config(self):
        """Load configuration from file."""
        if os.path.exists(self.config_file):
            with open(self.config_file, "r") as file:
                for line in file:
                    line = line.strip()
                    if line and not line.startswith("#"):
                        if "=" in line:
                            key, value = line.split("=", 1)
                            self.config[key.strip()] = value.strip()
            print("Configuration loaded")
        else:
            print("No configuration file found, using defaults")
    
    def save_config(self):
        """Save configuration to file."""
        with open(self.config_file, "w") as file:
            file.write("# Application Configuration\n")
            file.write("# Generated automatically\n\n")
            
            for key, value in self.config.items():
                file.write(f"{key} = {value}\n")
        
        print("Configuration saved")
    
    def get(self, key, default=None):
        """Get configuration value."""
        return self.config.get(key, default)
    
    def set(self, key, value):
        """Set configuration value."""
        self.config[key] = value
        print(f"Config set: {key} = {value}")
    
    def remove(self, key):
        """Remove configuration key."""
        if key in self.config:
            del self.config[key]
            print(f"Config removed: {key}")
    
    def display_config(self):
        """Display all configuration."""
        print("\n=== Current Configuration ===")
        if not self.config:
            print("No configuration set")
            return
        
        for key, value in self.config.items():
            print(f"{key}: {value}")

# Real-world example: CSV file processor
class CSVProcessor:
    """Simple CSV file processor."""
    
    def __init__(self):
        self.headers = []
        self.data = []
    
    def read_csv(self, filename):
        """Read CSV file."""
        try:
            with open(filename, "r") as file:
                lines = file.readlines()
            
            if not lines:
                print("Empty CSV file")
                return
            
            # Parse headers
            self.headers = [h.strip() for h in lines[0].split(",")]
            
            # Parse data
            self.data = []
            for line in lines[1:]:
                if line.strip():
                    values = [v.strip() for v in line.split(",")]
                    row = dict(zip(self.headers, values))
                    self.data.append(row)
            
            print(f"Loaded {len(self.data)} rows from {filename}")
            
        except FileNotFoundError:
            print(f"File not found: {filename}")
        except Exception as e:
            print(f"Error reading CSV: {e}")
    
    def write_csv(self, filename):
        """Write data to CSV file."""
        try:
            with open(filename, "w") as file:
                # Write headers
                file.write(",".join(self.headers) + "\n")
                
                # Write data
                for row in self.data:
                    values = [str(row.get(header, "")) for header in self.headers]
                    file.write(",".join(values) + "\n")
            
            print(f"Saved {len(self.data)} rows to {filename}")
            
        except Exception as e:
            print(f"Error writing CSV: {e}")
    
    def add_row(self, row_data):
        """Add a row to the data."""
        if not self.headers:
            self.headers = list(row_data.keys())
        
        self.data.append(row_data)
        print(f"Added row: {row_data}")
    
    def get_column(self, column_name):
        """Get all values from a column."""
        return [row.get(column_name) for row in self.data]
    
    def filter_rows(self, column_name, value):
        """Filter rows by column value."""
        return [row for row in self.data if row.get(column_name) == value]
    
    def display_data(self, limit=10):
        """Display data in table format."""
        if not self.data:
            print("No data to display")
            return
        
        print(f"\n=== Data (showing {min(limit, len(self.data))} rows) ===")
        
        # Display headers
        header_line = " | ".join(f"{h:15}" for h in self.headers)
        print(header_line)
        print("-" * len(header_line))
        
        # Display rows
        for i, row in enumerate(self.data[:limit]):
            values = [str(row.get(h, ""))[:14] for h in self.headers]
            row_line = " | ".join(f"{v:15}" for v in values)
            print(row_line)
        
        if len(self.data) > limit:
            print(f"... and {len(self.data) - limit} more rows")

if __name__ == "__main__":
    # Run basic examples
    read_file_example()
    write_file_example()
    file_modes_example()
    file_paths_example()
    
    # Real-world examples
    print("\n=== Real-World Examples ===")
    
    # Log manager
    print("\n--- Log Manager ---")
    logger = LogManager("application.log")
    
    logger.info("Application started")
    logger.debug("Loading configuration")
    logger.warning("Low disk space")
    logger.error("Database connection failed")
    logger.critical("System shutdown")
    
    print("\nRecent logs:")
    recent_logs = logger.read_logs()
    for log in recent_logs[-3:]:
        print(log.strip())
    
    # Configuration handler
    print("\n--- Configuration Handler ---")
    config = ConfigHandler("app_config.ini")
    
    config.set("database_host", "localhost")
    config.set("database_port", "5432")
    config.set("debug_mode", "true")
    config.set("max_connections", "100")
    
    config.display_config()
    config.save_config()
    
    # CSV processor
    print("\n--- CSV Processor ---")
    csv_processor = CSVProcessor()
    
    # Add sample data
    csv_processor.add_row({"name": "Alice", "age": "25", "city": "New York"})
    csv_processor.add_row({"name": "Bob", "age": "30", "city": "Los Angeles"})
    csv_processor.add_row({"name": "Charlie", "age": "35", "city": "Chicago"})
    
    # Save to file
    csv_processor.write_csv("people.csv")
    
    # Read back and display
    csv_processor.read_csv("people.csv")
    csv_processor.display_data()
    
    # Filter example
    filtered = csv_processor.filter_rows("age", "25")
    print(f"\nPeople aged 25: {filtered}")
    
    # Clean up
    import os
    for file in ["sample.txt", "output.txt", "output_lines.txt", "binary.dat", "readwrite.txt"]:
        if os.path.exists(file):
            os.remove(file)
    
    if os.path.exists("test_directory"):
        import shutil
        shutil.rmtree("test_directory")
