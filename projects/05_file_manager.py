"""
File Manager Project
==================

A command-line file management utility demonstrating file system operations,
directory traversal, and file manipulation.
"""

import os
import shutil
from datetime import datetime
from pathlib import Path

class FileManager:
    """File management utility for common file operations."""
    
    def __init__(self, base_directory="."):
        self.base_directory = Path(base_directory).resolve()
        self.current_directory = self.base_directory
    
    def list_directory(self, path=None, show_hidden=False):
        """List contents of a directory."""
        target_path = Path(path) if path else self.current_directory
        
        if not target_path.exists():
            print(f"Directory not found: {target_path}")
            return []
        
        if not target_path.is_dir():
            print(f"Not a directory: {target_path}")
            return []
        
        try:
            items = []
            for item in target_path.iterdir():
                if not show_hidden and item.name.startswith('.'):
                    continue
                
                item_type = "DIR " if item.is_dir() else "FILE"
                size = self._get_size(item) if item.is_file() else ""
                modified = datetime.fromtimestamp(item.stat().st_mtime).strftime("%Y-%m-%d %H:%M")
                
                items.append({
                    'name': item.name,
                    'type': item_type,
                    'size': size,
                    'modified': modified,
                    'path': item
                })
            
            # Sort by type (directories first), then name
            items.sort(key=lambda x: (x['type'] != 'DIR ', x['name'].lower()))
            
            return items
            
        except PermissionError:
            print(f"Permission denied: {target_path}")
            return []
    
    def display_directory(self, path=None, show_hidden=False):
        """Display directory contents in formatted table."""
        items = self.list_directory(path, show_hidden)
        
        if not items:
            print("Directory is empty or inaccessible")
            return
        
        print(f"\nDirectory: {path if path else str(self.current_directory)}")
        print("="*80)
        print(f"{'Type':<6} {'Size':<12} {'Modified':<17} {'Name'}")
        print("="*80)
        
        for item in items:
            size_str = item['size'] if item['size'] else ""
            print(f"{item['type']:<6} {size_str:<12} {item['modified']:<17} {item['name']}")
        
        print("="*80)
        print(f"Total: {len(items)} items")
    
    def _get_size(self, path):
        """Get human-readable file size."""
        size = path.stat().st_size
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024:
                return f"{size:.1f} {unit}"
            size /= 1024
        return f"{size:.1f} TB"
    
    def change_directory(self, path):
        """Change current directory."""
        target_path = Path(path)
        
        if not target_path.is_absolute():
            target_path = self.current_directory / target_path
        
        if target_path.exists() and target_path.is_dir():
            self.current_directory = target_path.resolve()
            print(f"Changed to: {self.current_directory}")
        else:
            print(f"Directory not found: {path}")
    
    def make_directory(self, name):
        """Create a new directory."""
        target_path = self.current_directory / name
        
        if target_path.exists():
            print(f"Directory already exists: {name}")
            return False
        
        try:
            target_path.mkdir(parents=True)
            print(f"Created directory: {name}")
            return True
        except PermissionError:
            print(f"Permission denied: Cannot create directory")
            return False
    
    def remove_directory(self, name, recursive=False):
        """Remove a directory."""
        target_path = self.current_directory / name
        
        if not target_path.exists():
            print(f"Directory not found: {name}")
            return False
        
        if not target_path.is_dir():
            print(f"Not a directory: {name}")
            return False
        
        try:
            if recursive:
                shutil.rmtree(target_path)
                print(f"Removed directory and contents: {name}")
            else:
                target_path.rmdir()
                print(f"Removed empty directory: {name}")
            return True
        except OSError as e:
            print(f"Error removing directory: {e}")
            return False
    
    def create_file(self, name, content=""):
        """Create a new file with content."""
        target_path = self.current_directory / name
        
        if target_path.exists():
            print(f"File already exists: {name}")
            return False
        
        try:
            with open(target_path, 'w') as file:
                file.write(content)
            print(f"Created file: {name}")
            return True
        except PermissionError:
            print(f"Permission denied: Cannot create file")
            return False
    
    def read_file(self, name):
        """Read and display file contents."""
        target_path = self.current_directory / name
        
        if not target_path.exists():
            print(f"File not found: {name}")
            return None
        
        if not target_path.is_file():
            print(f"Not a file: {name}")
            return None
        
        try:
            with open(target_path, 'r') as file:
                content = file.read()
            
            print(f"\n=== Contents of {name} ===")
            print(content)
            print("="*50)
            return content
            
        except PermissionError:
            print(f"Permission denied: Cannot read file")
            return None
        except UnicodeDecodeError:
            print(f"Cannot read binary file as text")
            return None
    
    def write_file(self, name, content, append=False):
        """Write content to a file."""
        target_path = self.current_directory / name
        
        try:
            mode = 'a' if append else 'w'
            with open(target_path, mode) as file:
                file.write(content)
            
            action = "Appended to" if append else "Wrote to"
            print(f"{action} file: {name}")
            return True
            
        except PermissionError:
            print(f"Permission denied: Cannot write to file")
            return False
    
    def delete_file(self, name):
        """Delete a file."""
        target_path = self.current_directory / name
        
        if not target_path.exists():
            print(f"File not found: {name}")
            return False
        
        if not target_path.is_file():
            print(f"Not a file: {name}")
            return False
        
        try:
            target_path.unlink()
            print(f"Deleted file: {name}")
            return True
        except PermissionError:
            print(f"Permission denied: Cannot delete file")
            return False
    
    def copy_file(self, source, destination):
        """Copy a file to destination."""
        source_path = self.current_directory / source
        dest_path = self.current_directory / destination
        
        if not source_path.exists():
            print(f"Source file not found: {source}")
            return False
        
        if not source_path.is_file():
            print(f"Not a file: {source}")
            return False
        
        try:
            shutil.copy2(source_path, dest_path)
            print(f"Copied {source} to {destination}")
            return True
        except PermissionError:
            print(f"Permission denied: Cannot copy file")
            return False
    
    def move_file(self, source, destination):
        """Move a file to destination."""
        source_path = self.current_directory / source
        dest_path = self.current_directory / destination
        
        if not source_path.exists():
            print(f"Source file not found: {source}")
            return False
        
        try:
            shutil.move(str(source_path), str(dest_path))
            print(f"Moved {source} to {destination}")
            return True
        except PermissionError:
            print(f"Permission denied: Cannot move file")
            return False
    
    def rename_file(self, old_name, new_name):
        """Rename a file or directory."""
        old_path = self.current_directory / old_name
        new_path = self.current_directory / new_name
        
        if not old_path.exists():
            print(f"File/directory not found: {old_name}")
            return False
        
        if new_path.exists():
            print(f"Destination already exists: {new_name}")
            return False
        
        try:
            old_path.rename(new_path)
            print(f"Renamed {old_name} to {new_name}")
            return True
        except PermissionError:
            print(f"Permission denied: Cannot rename")
            return False
    
    def search_files(self, pattern, recursive=False):
        """Search for files matching pattern."""
        results = []
        
        if recursive:
            search_path = self.current_directory.rglob(pattern)
        else:
            search_path = self.current_directory.glob(pattern)
        
        for item in search_path:
            if item.is_file():
                relative_path = item.relative_to(self.current_directory)
                size = self._get_size(item)
                results.append({
                    'name': item.name,
                    'path': str(relative_path),
                    'size': size
                })
        
        return results
    
    def get_directory_size(self, path=None):
        """Get total size of a directory."""
        target_path = Path(path) if path else self.current_directory
        
        if not target_path.exists() or not target_path.is_dir():
            print(f"Not a directory: {target_path}")
            return 0
        
        total_size = 0
        for item in target_path.rglob('*'):
            if item.is_file():
                total_size += item.stat().st_size
        
        return total_size
    
    def get_file_info(self, name):
        """Get detailed information about a file."""
        target_path = self.current_directory / name
        
        if not target_path.exists():
            print(f"File not found: {name}")
            return None
        
        stats = target_path.stat()
        
        info = {
            'name': target_path.name,
            'size': self._get_size(target_path),
            'type': 'Directory' if target_path.is_dir() else 'File',
            'created': datetime.fromtimestamp(stats.st_ctime).strftime("%Y-%m-%d %H:%M:%S"),
            'modified': datetime.fromtimestamp(stats.st_mtime).strftime("%Y-%m-%d %H:%M:%S"),
            'accessed': datetime.fromtimestamp(stats.st_atime).strftime("%Y-%m-%d %H:%M:%S"),
            'path': str(target_path.resolve())
        }
        
        return info
    
    def display_file_info(self, name):
        """Display file information in formatted table."""
        info = self.get_file_info(name)
        
        if not info:
            return
        
        print(f"\n=== File Information ===")
        print(f"Name: {info['name']}")
        print(f"Type: {info['type']}")
        print(f"Size: {info['size']}")
        print(f"Created: {info['created']}")
        print(f"Modified: {info['modified']}")
        print(f"Accessed: {info['accessed']}")
        print(f"Path: {info['path']}")
        print("="*50)

class FileManagerCLI:
    """Command-line interface for file manager."""
    
    def __init__(self, base_directory="."):
        self.manager = FileManager(base_directory)
        self.commands = {
            'ls': self.list_command,
            'cd': self.change_dir_command,
            'mkdir': self.make_dir_command,
            'rmdir': self.remove_dir_command,
            'touch': self.create_file_command,
            'cat': self.read_file_command,
            'write': self.write_file_command,
            'rm': self.delete_file_command,
            'cp': self.copy_file_command,
            'mv': self.move_file_command,
            'rename': self.rename_file_command,
            'search': self.search_command,
            'info': self.info_command,
            'pwd': self.pwd_command,
            'help': self.help_command,
            'exit': self.exit_command
        }
    
    def list_command(self):
        """List directory contents."""
        args = input("Path [optional]: ").strip()
        show_hidden = input("Show hidden? (y/n) [n]: ").strip().lower() == 'y'
        
        path = args if args else None
        self.manager.display_directory(path, show_hidden)
    
    def change_dir_command(self):
        """Change current directory."""
        path = input("Directory path: ").strip()
        if path:
            self.manager.change_directory(path)
    
    def make_dir_command(self):
        """Create a new directory."""
        name = input("Directory name: ").strip()
        if name:
            self.manager.make_directory(name)
    
    def remove_dir_command(self):
        """Remove a directory."""
        name = input("Directory name: ").strip()
        if name:
            recursive = input("Recursive? (y/n) [n]: ").strip().lower() == 'y'
            self.manager.remove_directory(name, recursive)
    
    def create_file_command(self):
        """Create a new file."""
        name = input("File name: ").strip()
        if name:
            content = input("Content [optional]: ").strip()
            self.manager.create_file(name, content)
    
    def read_file_command(self):
        """Read file contents."""
        name = input("File name: ").strip()
        if name:
            self.manager.read_file(name)
    
    def write_file_command(self):
        """Write content to file."""
        name = input("File name: ").strip()
        if name:
            content = input("Content: ").strip()
            append = input("Append? (y/n) [n]: ").strip().lower() == 'y'
            self.manager.write_file(name, content, append)
    
    def delete_file_command(self):
        """Delete a file."""
        name = input("File name: ").strip()
        if name:
            confirm = input(f"Delete {name}? (y/n): ").strip().lower()
            if confirm == 'y':
                self.manager.delete_file(name)
    
    def copy_file_command(self):
        """Copy a file."""
        source = input("Source file: ").strip()
        destination = input("Destination: ").strip()
        if source and destination:
            self.manager.copy_file(source, destination)
    
    def move_file_command(self):
        """Move a file."""
        source = input("Source file: ").strip()
        destination = input("Destination: ").strip()
        if source and destination:
            self.manager.move_file(source, destination)
    
    def rename_file_command(self):
        """Rename a file."""
        old_name = input("Current name: ").strip()
        new_name = input("New name: ").strip()
        if old_name and new_name:
            self.manager.rename_file(old_name, new_name)
    
    def search_command(self):
        """Search for files."""
        pattern = input("Search pattern: ").strip()
        if pattern:
            recursive = input("Recursive? (y/n) [n]: ").strip().lower() == 'y'
            results = self.manager.search_files(pattern, recursive)
            
            if results:
                print(f"\nFound {len(results)} results:")
                print("="*60)
                print(f"{'Name':<20} {'Path':<25} {'Size'}")
                print("="*60)
                for result in results:
                    print(f"{result['name']:<20} {result['path']:<25} {result['size']}")
                print("="*60)
            else:
                print("No results found")
    
    def info_command(self):
        """Get file information."""
        name = input("File/directory name: ").strip()
        if name:
            self.manager.display_file_info(name)
    
    def pwd_command(self):
        """Print working directory."""
        print(f"Current directory: {self.manager.current_directory}")
    
    def help_command(self):
        """Show help information."""
        print("\n=== File Manager Help ===")
        print("Available commands:")
        for cmd, desc in self.commands.items():
            if cmd != 'help':
                print(f"  {cmd:<10} - {desc.__doc__}")
        print("\nNavigation:")
        print("  ls        - List directory contents")
        print("  cd        - Change directory")
        print("  pwd       - Print working directory")
        print("\nFile Operations:")
        print("  touch     - Create new file")
        print("  cat       - Read file contents")
        print("  write     - Write to file")
        print("  rm        - Delete file")
        print("  cp        - Copy file")
        print("  mv        - Move file")
        print("  rename    - Rename file")
        print("\nDirectory Operations:")
        print("  mkdir     - Create directory")
        print("  rmdir     - Remove directory")
        print("\nUtilities:")
        print("  search    - Search for files")
        print("  info      - Get file information")
    
    def exit_command(self):
        """Exit the application."""
        print("\nGoodbye!")
        return True
    
    def run(self):
        """Run the file manager application."""
        print("=== File Manager ===")
        print(f"Current directory: {self.manager.current_directory}")
        print("Type 'help' for available commands")
        
        while True:
            try:
                command = input(f"\n{self.manager.current_directory}> ").strip().lower()
                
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
    # Run file manager demo
    print("=== File Manager Demo ===")
    
    # Create a temporary directory for demo
    import tempfile
    temp_dir = tempfile.mkdtemp()
    manager = FileManager(temp_dir)
    
    print(f"Working in temporary directory: {temp_dir}")
    
    # Create some files and directories
    manager.make_directory("documents")
    manager.make_directory("images")
    manager.create_file("readme.txt", "This is a readme file")
    manager.create_file("notes.txt", "Some important notes")
    manager.create_file("data.json", '{"key": "value"}')
    
    # List directory
    manager.display_directory()
    
    # Change to documents directory
    manager.change_directory("documents")
    manager.create_file("report.doc", "Report content")
    manager.create_file("summary.txt", "Summary content")
    
    # List documents
    manager.display_directory()
    
    # Go back to parent
    manager.change_directory("..")
    
    # Search for files
    print("\n--- Search for .txt files ---")
    results = manager.search_files("*.txt", recursive=True)
    for result in results:
        print(f"Found: {result['path']} ({result['size']})")
    
    # Get file info
    manager.display_file_info("readme.txt")
    
    # Copy and move files
    manager.copy_file("readme.txt", "documents/readme_backup.txt")
    manager.move_file("notes.txt", "documents/notes.txt")
    
    # Clean up
    print(f"\nCleaning up temporary directory: {temp_dir}")
    shutil.rmtree(temp_dir)
    print("Cleanup complete")
