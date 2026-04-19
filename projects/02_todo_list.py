"""
Todo List Application
====================

A todo list application that manages tasks with priorities
and completion status. Demonstrates data structures and file handling.

Features:
- Add, complete, delete tasks
- Priority levels
- Task filtering
- JSON persistence
"""

import json
import os
import datetime

class TodoItem:
    """Individual todo item."""
    
    def __init__(self, title, description="", priority="medium"):
        self.title = title
        self.description = description
        self.priority = priority  # low, medium, high
        self.completed = False
        self.created_at = datetime.datetime.now()
        self.completed_at = None
    
    def complete(self):
        """Mark todo as completed."""
        self.completed = True
        self.completed_at = datetime.datetime.now()
    
    def to_dict(self):
        """Convert todo to dictionary."""
        return {
            'title': self.title,
            'description': self.description,
            'priority': self.priority,
            'completed': self.completed,
            'created_at': self.created_at.isoformat(),
            'completed_at': self.completed_at.isoformat() if self.completed_at else None
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create todo from dictionary."""
        todo = cls(data['title'], data.get('description', ''), data.get('priority', 'medium'))
        todo.completed = data['completed']
        todo.created_at = datetime.datetime.fromisoformat(data['created_at'])
        if data['completed_at']:
            todo.completed_at = datetime.datetime.fromisoformat(data['completed_at'])
        return todo
    
    def __str__(self):
        status = "✓" if self.completed else "○"
        return f"[{status}] {self.title} ({self.priority})"

class TodoList:
    """Todo list manager."""
    
    def __init__(self, filename="todos.json"):
        self.filename = filename
        self.todos = []
        self.load_todos()
    
    def add_todo(self, title, description="", priority="medium"):
        """Add a new todo item."""
        if priority not in ['low', 'medium', 'high']:
            print("Priority must be: low, medium, or high")
            return False
        
        todo = TodoItem(title, description, priority)
        self.todos.append(todo)
        self.save_todos()
        print(f"Added: {todo}")
        return True
    
    def complete_todo(self, index):
        """Mark todo as completed."""
        if 0 <= index < len(self.todos):
            self.todos[index].complete()
            self.save_todos()
            print(f"Completed: {self.todos[index].title}")
            return True
        else:
            print("Invalid todo index!")
            return False
    
    def delete_todo(self, index):
        """Delete a todo item."""
        if 0 <= index < len(self.todos):
            deleted_title = self.todos[index].title
            del self.todos[index]
            self.save_todos()
            print(f"Deleted: {deleted_title}")
            return True
        else:
            print("Invalid todo index!")
            return False
    
    def list_todos(self, show_completed=True, filter_priority=None):
        """List todo items with optional filtering."""
        todos_to_show = self.todos
        
        if not show_completed:
            todos_to_show = [todo for todo in self.todos if not todo.completed]
        
        if filter_priority:
            todos_to_show = [todo for todo in todos_to_show if todo.priority == filter_priority]
        
        if not todos_to_show:
            print("No todos to show!")
            return []
        
        # Sort by priority and completion status
        priority_order = {'high': 3, 'medium': 2, 'low': 1}
        sorted_todos = sorted(todos_to_show, 
                             key=lambda x: (not x.completed, priority_order[x.priority]), 
                             reverse=True)
        
        return sorted_todos
    
    def get_statistics(self):
        """Get todo statistics."""
        total = len(self.todos)
        completed = sum(1 for todo in self.todos if todo.completed)
        pending = total - completed
        
        by_priority = {}
        for todo in self.todos:
            if not todo.completed:
                if todo.priority not in by_priority:
                    by_priority[todo.priority] = 0
                by_priority[todo.priority] += 1
        
        return {
            'total': total,
            'completed': completed,
            'pending': pending,
            'completion_rate': (completed / total * 100) if total > 0 else 0,
            'by_priority': by_priority
        }
    
    def save_todos(self):
        """Save todos to file."""
        data = [todo.to_dict() for todo in self.todos]
        with open(self.filename, 'w') as file:
            json.dump(data, file, indent=2)
    
    def load_todos(self):
        """Load todos from file."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as file:
                    data = json.load(file)
                    self.todos = [TodoItem.from_dict(todo_data) for todo_data in data]
            except (json.JSONDecodeError, KeyError):
                print("Error loading todos file!")
                self.todos = []
        else:
            self.todos = []

def main():
    """Main function to run the todo list."""
    todo_list = TodoList()
    
    # Add sample todos
    todo_list.add_todo("Buy groceries", "Milk, eggs, bread, fruits", "high")
    todo_list.add_todo("Finish Python project", "Complete todo list application", "high")
    todo_list.add_todo("Call mom", "Wish her happy birthday", "medium")
    todo_list.add_todo("Read book", "Finish reading 'Clean Code'", "low")
    
    # List all todos
    print("\nAll todos:")
    todos = todo_list.list_todos()
    for i, todo in enumerate(todos):
        print(f"  {i}: {todo}")
    
    # Complete some todos
    todo_list.complete_todo(0)  # Complete first todo
    todo_list.complete_todo(2)  # Complete third todo
    
    # Show pending todos
    print(f"\nPending todos:")
    pending = todo_list.list_todos(show_completed=False)
    for i, todo in enumerate(pending):
        print(f"  {i}: {todo}")
    
    # Show high priority todos
    print(f"\nHigh priority todos:")
    high_priority = todo_list.list_todos(filter_priority="high")
    for i, todo in enumerate(high_priority):
        print(f"  {i}: {todo}")
    
    # Show statistics
    stats = todo_list.get_statistics()
    print(f"\nTodo Statistics:")
    print(f"  Total: {stats['total']}")
    print(f"  Completed: {stats['completed']}")
    print(f"  Pending: {stats['pending']}")
    print(f"  Completion rate: {stats['completion_rate']:.1f}%")
    print(f"  Pending by priority: {stats['by_priority']}")
    
    # Delete a todo
    todo_list.delete_todo(1)  # Delete second todo
    
    # Final list
    print(f"\nFinal todo list:")
    final_todos = todo_list.list_todos()
    for i, todo in enumerate(final_todos):
        print(f"  {i}: {todo}")

if __name__ == "__main__":
    main()
