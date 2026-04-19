"""
Todo App Project
==================

A command-line todo application demonstrating Python concepts.
This project showcases file I/O, data structures, and user interaction.
"""

import json
import os
from datetime import datetime

class TodoApp:
    """Simple todo application with file persistence."""
    
    def __init__(self, filename="todos.json"):
        self.filename = filename
        self.todos = []
        self.load_todos()
    
    def load_todos(self):
        """Load todos from JSON file."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as file:
                    self.todos = json.load(file)
                print(f"Loaded {len(self.todos)} todos from {self.filename}")
            except json.JSONDecodeError:
                print("Error: Invalid JSON format")
                self.todos = []
            except Exception as e:
                print(f"Error loading todos: {e}")
                self.todos = []
        else:
            print("No existing todo file found. Starting fresh.")
    
    def save_todos(self):
        """Save todos to JSON file."""
        try:
            with open(self.filename, 'w') as file:
                json.dump(self.todos, file, indent=2)
            print(f"Saved {len(self.todos)} todos to {self.filename}")
        except Exception as e:
            print(f"Error saving todos: {e}")
    
    def add_todo(self, title, description="", priority="medium"):
        """Add a new todo item."""
        todo = {
            'id': len(self.todos) + 1,
            'title': title,
            'description': description,
            'priority': priority,
            'completed': False,
            'created_at': datetime.now().isoformat(),
            'completed_at': None
        }
        
        self.todos.append(todo)
        self.save_todos()
        print(f"Added todo: {title}")
    
    def complete_todo(self, todo_id):
        """Mark a todo as completed."""
        for todo in self.todos:
            if todo['id'] == todo_id:
                todo['completed'] = True
                todo['completed_at'] = datetime.now().isoformat()
                self.save_todos()
                print(f"Completed todo: {todo['title']}")
                return True
        
        print(f"Todo with ID {todo_id} not found")
        return False
    
    def delete_todo(self, todo_id):
        """Delete a todo item."""
        for i, todo in enumerate(self.todos):
            if todo['id'] == todo_id:
                deleted_title = self.todos[i]['title']
                del self.todos[i]
                self.save_todos()
                print(f"Deleted todo: {deleted_title}")
                return True
        
        print(f"Todo with ID {todo_id} not found")
        return False
    
    def list_todos(self, status="all", priority_filter=None):
        """List todos with optional filters."""
        filtered_todos = self.todos.copy()
        
        # Filter by status
        if status == "completed":
            filtered_todos = [t for t in filtered_todos if t['completed']]
        elif status == "pending":
            filtered_todos = [t for t in filtered_todos if not t['completed']]
        
        # Filter by priority
        if priority_filter:
            filtered_todos = [t for t in filtered_todos if t['priority'] == priority_filter]
        
        if not filtered_todos:
            print("No todos found matching criteria")
            return
        
        # Sort by priority and ID
        priority_order = {'high': 0, 'medium': 1, 'low': 2}
        filtered_todos.sort(key=lambda x: (priority_order.get(x['priority'], 3), x['id']))
        
        self.display_todos(filtered_todos)
    
    def display_todos(self, todos):
        """Display todos in a formatted table."""
        print("\n" + "="*80)
        print(f"{'ID':<5} {'Status':<10} {'Priority':<10} {'Title':<30} {'Created':<20}")
        print("="*80)
        
        for todo in todos:
            status = "✓" if todo['completed'] else "○"
            priority = todo['priority'].upper()
            title = todo['title'][:27] + "..." if len(todo['title']) > 30 else todo['title']
            created = todo['created_at'][:10] if todo['created_at'] else "N/A"
            
            print(f"{todo['id']:<5} {status:<10} {priority:<10} {title:<30} {created:<20}")
        
        print("="*80)
    
    def get_statistics(self):
        """Display todo statistics."""
        total = len(self.todos)
        completed = sum(1 for t in self.todos if t['completed'])
        pending = total - completed
        
        priority_counts = {'high': 0, 'medium': 0, 'low': 0}
        for todo in self.todos:
            if not todo['completed']:
                priority_counts[todo['priority']] += 1
        
        print(f"\n=== Todo Statistics ===")
        print(f"Total todos: {total}")
        print(f"Completed: {completed}")
        print(f"Pending: {pending}")
        print(f"Completion rate: {(completed/total*100):.1f}%" if total > 0 else "N/A")
        print(f"\nPending by priority:")
        print(f"  High: {priority_counts['high']}")
        print(f"  Medium: {priority_counts['medium']}")
        print(f"  Low: {priority_counts['low']}")

class TodoCLI:
    """Command-line interface for the todo app."""
    
    def __init__(self):
        self.app = TodoApp()
        self.commands = {
            'add': self.add_todo_interactive,
            'list': self.list_todos_interactive,
            'complete': self.complete_todo_interactive,
            'delete': self.delete_todo_interactive,
            'stats': self.show_statistics,
            'help': self.show_help,
            'exit': self.exit_app
        }
    
    def add_todo_interactive(self):
        """Interactive todo addition."""
        print("\n--- Add New Todo ---")
        title = input("Title: ").strip()
        if not title:
            print("Title is required!")
            return
        
        description = input("Description (optional): ").strip()
        
        print("Priority (high/medium/low):")
        priority = input("Priority [medium]: ").strip().lower()
        if priority not in ['high', 'medium', 'low']:
            priority = 'medium'
        
        self.app.add_todo(title, description, priority)
    
    def list_todos_interactive(self):
        """Interactive todo listing."""
        print("\n--- List Todos ---")
        print("Filter options: all, completed, pending")
        status_filter = input("Status filter [all]: ").strip().lower()
        if status_filter not in ['all', 'completed', 'pending']:
            status_filter = 'all'
        
        print("Filter by priority (high/medium/low) or press Enter for all:")
        priority_filter = input("Priority filter: ").strip().lower()
        if priority_filter not in ['high', 'medium', 'low']:
            priority_filter = None
        
        self.app.list_todos(status_filter, priority_filter)
    
    def complete_todo_interactive(self):
        """Interactive todo completion."""
        print("\n--- Complete Todo ---")
        try:
            todo_id = int(input("Enter todo ID to complete: "))
            self.app.complete_todo(todo_id)
        except ValueError:
            print("Invalid ID! Please enter a number.")
    
    def delete_todo_interactive(self):
        """Interactive todo deletion."""
        print("\n--- Delete Todo ---")
        try:
            todo_id = int(input("Enter todo ID to delete: "))
            self.app.delete_todo(todo_id)
        except ValueError:
            print("Invalid ID! Please enter a number.")
    
    def show_statistics(self):
        """Show todo statistics."""
        self.app.get_statistics()
    
    def show_help(self):
        """Show help information."""
        print("\n=== Todo App Help ===")
        print("Available commands:")
        for cmd, desc in self.commands.items():
            if cmd != 'help':
                print(f"  {cmd:<10} - {desc.__doc__}")
        print("\nExamples:")
        print("  add      - Add a new todo item")
        print("  list     - List all todos")
        print("  complete  - Mark a todo as completed")
        print("  delete   - Delete a todo item")
        print("  stats    - Show todo statistics")
        print("  help     - Show this help message")
        print("  exit     - Exit the application")
    
    def exit_app(self):
        """Exit the application."""
        print("\nGoodbye! Your todos have been saved.")
        return True
    
    def run(self):
        """Run the todo application."""
        print("=== Todo App ===")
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

# Real-world example: Enhanced todo with categories
class EnhancedTodoApp(TodoApp):
    """Enhanced todo app with categories and due dates."""
    
    def __init__(self, filename="enhanced_todos.json"):
        super().__init__(filename)
        self.categories = ["Personal", "Work", "Shopping", "Health", "Learning"]
    
    def add_todo(self, title, description="", priority="medium", category="Personal", due_date=None):
        """Add a new todo with category and due date."""
        todo = {
            'id': len(self.todos) + 1,
            'title': title,
            'description': description,
            'priority': priority,
            'category': category,
            'due_date': due_date,
            'completed': False,
            'created_at': datetime.now().isoformat(),
            'completed_at': None
        }
        
        self.todos.append(todo)
        self.save_todos()
        print(f"Added todo: {title} (Category: {category})")
    
    def get_overdue_todos(self):
        """Get todos that are overdue."""
        overdue = []
        now = datetime.now()
        
        for todo in self.todos:
            if not todo['completed'] and todo['due_date']:
                due_date = datetime.fromisoformat(todo['due_date'])
                if due_date < now:
                    overdue.append(todo)
        
        return overdue
    
    def get_todos_by_category(self, category):
        """Get todos by category."""
        return [todo for todo in self.todos if todo['category'] == category]
    
    def display_enhanced_todos(self, todos):
        """Display todos with enhanced formatting."""
        print("\n" + "="*100)
        print(f"{'ID':<5} {'Status':<10} {'Priority':<10} {'Category':<12} {'Title':<30} {'Due Date':<12}")
        print("="*100)
        
        for todo in todos:
            status = "✓" if todo['completed'] else "○"
            priority = todo['priority'].upper()
            category = todo['category']
            title = todo['title'][:27] + "..." if len(todo['title']) > 30 else todo['title']
            due_date = todo['due_date'][:10] if todo['due_date'] else "No due date"
            
            # Check if overdue
            if not todo['completed'] and todo['due_date']:
                due = datetime.fromisoformat(todo['due_date'])
                if due < datetime.now():
                    due_date += " (OVERDUE)"
            
            print(f"{todo['id']:<5} {status:<10} {priority:<10} {category:<12} {title:<30} {due_date:<12}")
        
        print("="*100)
    
    def get_category_statistics(self):
        """Get statistics by category."""
        category_stats = {}
        
        for category in self.categories:
            category_todos = self.get_todos_by_category(category)
            completed = sum(1 for t in category_todos if t['completed'])
            total = len(category_todos)
            
            category_stats[category] = {
                'total': total,
                'completed': completed,
                'completion_rate': (completed/total*100) if total > 0 else 0
            }
        
        return category_stats

if __name__ == "__main__":
    # Run basic todo app
    print("=== Basic Todo App ===")
    basic_app = TodoCLI()
    
    # Add some sample todos
    basic_app.app.add_todo("Learn Python", "Complete the Python course", "high")
    basic_app.app.add_todo("Buy groceries", "Milk, eggs, bread", "medium")
    basic_app.app.add_todo("Exercise", "30 minutes workout", "low")
    
    # Show todos and statistics
    basic_app.app.list_todos()
    basic_app.app.get_statistics()
    
    # Complete a todo
    basic_app.app.complete_todo(1)
    
    # Show updated list
    basic_app.app.list_todos()
    
    # Enhanced todo app example
    print("\n\n=== Enhanced Todo App Example ===")
    enhanced_app = EnhancedTodoApp()
    
    # Add todos with categories and due dates
    enhanced_app.add_todo("Finish project", "Complete the web development project", "high", "Work", "2024-01-20")
    enhanced_app.add_todo("Buy birthday gift", "Get something nice for mom", "medium", "Personal", "2024-01-15")
    enhanced_app.add_todo("Study algorithms", "Practice sorting and searching", "medium", "Learning", "2024-01-25")
    
    # Display enhanced todos
    enhanced_app.list_todos()
    
    # Show overdue todos
    overdue = enhanced_app.get_overdue_todos()
    if overdue:
        print(f"\nOverdue todos: {len(overdue)}")
        for todo in overdue:
            print(f"  - {todo['title']} (Due: {todo['due_date']})")
    
    # Show category statistics
    category_stats = enhanced_app.get_category_statistics()
    print(f"\nCategory Statistics:")
    for category, stats in category_stats.items():
        print(f"  {category}: {stats['completed']}/{stats['total']} ({stats['completion_rate']:.1f}%)")
    
    # Clean up
    import os
    for file in ["todos.json", "enhanced_todos.json"]:
        if os.path.exists(file):
            os.remove(file)
            print(f"Cleaned up: {file}")
