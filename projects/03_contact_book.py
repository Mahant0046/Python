"""
Contact Book Project
==================

A command-line contact management system demonstrating data structures and file I/O.
This project showcases dictionary operations, JSON persistence, and search functionality.
"""

import json
import os
from datetime import datetime

class Contact:
    """Contact class representing a single contact."""
    
    def __init__(self, name, phone, email="", address="", category="Personal"):
        self.name = name
        self.phone = phone
        self.email = email
        self.address = address
        self.category = category
        self.created_at = datetime.now().isoformat()
        self.updated_at = self.created_at
    
    def to_dict(self):
        """Convert contact to dictionary for JSON storage."""
        return {
            'name': self.name,
            'phone': self.phone,
            'email': self.email,
            'address': self.address,
            'category': self.category,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create Contact from dictionary."""
        contact = cls(data['name'], data['phone'], data.get('email', ''), 
                     data.get('address', ''), data.get('category', 'Personal'))
        contact.created_at = data.get('created_at', datetime.now().isoformat())
        contact.updated_at = data.get('updated_at', datetime.now().isoformat())
        return contact
    
    def __str__(self):
        return f"{self.name} ({self.phone})"

class ContactBook:
    """Contact book management system."""
    
    def __init__(self, filename="contacts.json"):
        self.filename = filename
        self.contacts = []
        self.load_contacts()
    
    def load_contacts(self):
        """Load contacts from JSON file."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as file:
                    data = json.load(file)
                    self.contacts = [Contact.from_dict(contact) for contact in data]
                print(f"Loaded {len(self.contacts)} contacts from {self.filename}")
            except json.JSONDecodeError:
                print("Error: Invalid JSON format")
                self.contacts = []
            except Exception as e:
                print(f"Error loading contacts: {e}")
                self.contacts = []
        else:
            print("No existing contact file found. Starting fresh.")
    
    def save_contacts(self):
        """Save contacts to JSON file."""
        try:
            data = [contact.to_dict() for contact in self.contacts]
            with open(self.filename, 'w') as file:
                json.dump(data, file, indent=2)
            print(f"Saved {len(self.contacts)} contacts to {self.filename}")
        except Exception as e:
            print(f"Error saving contacts: {e}")
    
    def add_contact(self, name, phone, email="", address="", category="Personal"):
        """Add a new contact."""
        # Check for duplicates
        if any(contact.name.lower() == name.lower() for contact in self.contacts):
            print(f"Contact '{name}' already exists!")
            return False
        
        contact = Contact(name, phone, email, address, category)
        self.contacts.append(contact)
        self.save_contacts()
        print(f"Added contact: {name}")
        return True
    
    def update_contact(self, name, phone=None, email=None, address=None, category=None):
        """Update an existing contact."""
        for contact in self.contacts:
            if contact.name.lower() == name.lower():
                if phone:
                    contact.phone = phone
                if email is not None:
                    contact.email = email
                if address is not None:
                    contact.address = address
                if category:
                    contact.category = category
                contact.updated_at = datetime.now().isoformat()
                self.save_contacts()
                print(f"Updated contact: {name}")
                return True
        
        print(f"Contact '{name}' not found")
        return False
    
    def delete_contact(self, name):
        """Delete a contact."""
        for i, contact in enumerate(self.contacts):
            if contact.name.lower() == name.lower():
                deleted_name = self.contacts[i].name
                del self.contacts[i]
                self.save_contacts()
                print(f"Deleted contact: {deleted_name}")
                return True
        
        print(f"Contact '{name}' not found")
        return False
    
    def search_contacts(self, query):
        """Search contacts by name, phone, or email."""
        query = query.lower()
        results = []
        
        for contact in self.contacts:
            if (query in contact.name.lower() or 
                query in contact.phone or 
                query in contact.email.lower()):
                results.append(contact)
        
        return results
    
    def get_contacts_by_category(self, category):
        """Get all contacts in a specific category."""
        return [contact for contact in self.contacts if contact.category == category]
    
    def list_contacts(self, category_filter=None):
        """List all contacts with optional category filter."""
        filtered_contacts = self.contacts
        
        if category_filter:
            filtered_contacts = self.get_contacts_by_category(category_filter)
        
        if not filtered_contacts:
            print("No contacts found")
            return
        
        # Sort by name
        filtered_contacts.sort(key=lambda x: x.name.lower())
        
        self.display_contacts(filtered_contacts)
    
    def display_contacts(self, contacts):
        """Display contacts in formatted table."""
        print("\n" + "="*80)
        print(f"{'Name':<25} {'Phone':<15} {'Email':<25} {'Category':<12}")
        print("="*80)
        
        for contact in contacts:
            name = contact.name[:23] + "..." if len(contact.name) > 25 else contact.name
            email = contact.email[:22] + "..." if len(contact.email) > 25 else contact.email
            category = contact.category[:11]
            
            print(f"{name:<25} {contact.phone:<15} {email:<25} {category:<12}")
        
        print("="*80)
    
    def get_statistics(self):
        """Display contact book statistics."""
        total = len(self.contacts)
        categories = {}
        
        for contact in self.contacts:
            categories[contact.category] = categories.get(contact.category, 0) + 1
        
        print(f"\n=== Contact Book Statistics ===")
        print(f"Total contacts: {total}")
        print(f"\nContacts by category:")
        for category, count in categories.items():
            print(f"  {category}: {count}")
    
    def export_contacts(self, filename, format="json"):
        """Export contacts to file."""
        try:
            if format == "json":
                data = [contact.to_dict() for contact in self.contacts]
                with open(filename, 'w') as file:
                    json.dump(data, file, indent=2)
            elif format == "csv":
                import csv
                with open(filename, 'w', newline='') as file:
                    writer = csv.writer(file)
                    writer.writerow(['Name', 'Phone', 'Email', 'Address', 'Category'])
                    for contact in self.contacts:
                        writer.writerow([contact.name, contact.phone, 
                                       contact.email, contact.address, contact.category])
            
            print(f"Exported {len(self.contacts)} contacts to {filename}")
            
        except Exception as e:
            print(f"Error exporting contacts: {e}")

class ContactCLI:
    """Command-line interface for contact book."""
    
    def __init__(self):
        self.book = ContactBook()
        self.commands = {
            'add': self.add_contact_interactive,
            'list': self.list_contacts_interactive,
            'search': self.search_contacts_interactive,
            'update': self.update_contact_interactive,
            'delete': self.delete_contact_interactive,
            'stats': self.show_statistics,
            'export': self.export_contacts_interactive,
            'help': self.show_help,
            'exit': self.exit_app
        }
    
    def add_contact_interactive(self):
        """Interactive contact addition."""
        print("\n--- Add New Contact ---")
        name = input("Name: ").strip()
        if not name:
            print("Name is required!")
            return
        
        phone = input("Phone: ").strip()
        if not phone:
            print("Phone number is required!")
            return
        
        email = input("Email (optional): ").strip()
        address = input("Address (optional): ").strip()
        
        print("Category (Personal/Work/Family/Other):")
        category = input("Category [Personal]: ").strip()
        if not category:
            category = "Personal"
        
        self.book.add_contact(name, phone, email, address, category)
    
    def list_contacts_interactive(self):
        """Interactive contact listing."""
        print("\n--- List Contacts ---")
        print("Filter by category (Personal/Work/Family/Other) or press Enter for all:")
        category = input("Category filter: ").strip()
        
        if category and category not in ['Personal', 'Work', 'Family', 'Other']:
            print("Invalid category. Showing all contacts.")
            category = None
        
        self.book.list_contacts(category if category else None)
    
    def search_contacts_interactive(self):
        """Interactive contact search."""
        print("\n--- Search Contacts ---")
        query = input("Search query (name, phone, or email): ").strip()
        
        if not query:
            print("Search query is required!")
            return
        
        results = self.book.search_contacts(query)
        
        if results:
            print(f"\nFound {len(results)} matching contacts:")
            self.book.display_contacts(results)
        else:
            print("No contacts found matching your query")
    
    def update_contact_interactive(self):
        """Interactive contact update."""
        print("\n--- Update Contact ---")
        name = input("Enter contact name to update: ").strip()
        
        if not name:
            print("Contact name is required!")
            return
        
        # Check if contact exists
        if not any(contact.name.lower() == name.lower() for contact in self.book.contacts):
            print(f"Contact '{name}' not found")
            return
        
        phone = input("New phone (press Enter to keep current): ").strip()
        email = input("New email (press Enter to keep current): ").strip()
        address = input("New address (press Enter to keep current): ").strip()
        category = input("New category (press Enter to keep current): ").strip()
        
        self.book.update_contact(
            name,
            phone if phone else None,
            email if email else None,
            address if address else None,
            category if category else None
        )
    
    def delete_contact_interactive(self):
        """Interactive contact deletion."""
        print("\n--- Delete Contact ---")
        name = input("Enter contact name to delete: ").strip()
        
        if not name:
            print("Contact name is required!")
            return
        
        # Confirm deletion
        confirm = input(f"Are you sure you want to delete '{name}'? (y/n): ").strip().lower()
        if confirm == 'y':
            self.book.delete_contact(name)
        else:
            print("Deletion cancelled")
    
    def show_statistics(self):
        """Show contact book statistics."""
        self.book.get_statistics()
    
    def export_contacts_interactive(self):
        """Interactive contact export."""
        print("\n--- Export Contacts ---")
        filename = input("Export filename [contacts_export.json]: ").strip()
        if not filename:
            filename = "contacts_export.json"
        
        print("Format (json/csv):")
        format = input("Format [json]: ").strip().lower()
        if format not in ['json', 'csv']:
            format = 'json'
        
        self.book.export_contacts(filename, format)
    
    def show_help(self):
        """Show help information."""
        print("\n=== Contact Book Help ===")
        print("Available commands:")
        for cmd, desc in self.commands.items():
            if cmd != 'help':
                print(f"  {cmd:<10} - {desc.__doc__}")
        print("\nExamples:")
        print("  add      - Add a new contact")
        print("  list     - List all contacts")
        print("  search   - Search for contacts")
        print("  update   - Update an existing contact")
        print("  delete   - Delete a contact")
        print("  stats    - Show contact statistics")
        print("  export   - Export contacts to file")
        print("  help     - Show this help message")
        print("  exit     - Exit the application")
    
    def exit_app(self):
        """Exit the application."""
        print("\nGoodbye! Your contacts have been saved.")
        return True
    
    def run(self):
        """Run the contact book application."""
        print("=== Contact Book ===")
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
    # Run contact book
    print("=== Contact Book Demo ===")
    cli = ContactCLI()
    
    # Add sample contacts
    cli.book.add_contact("John Doe", "555-1234", "john@example.com", "123 Main St", "Personal")
    cli.book.add_contact("Jane Smith", "555-5678", "jane@example.com", "456 Oak Ave", "Work")
    cli.book.add_contact("Bob Johnson", "555-9012", "bob@example.com", "789 Pine Rd", "Family")
    
    # Show contacts and statistics
    cli.book.list_contacts()
    cli.book.get_statistics()
    
    # Search example
    print("\n--- Search Example ---")
    results = cli.book.search_contacts("john")
    print(f"Search for 'john': {len(results)} results")
    
    # Export example
    cli.book.export_contacts("demo_contacts.json", "json")
    
    # Clean up
    import os
    for file in ["contacts.json", "demo_contacts.json", "contacts_export.json"]:
        if os.path.exists(file):
            os.remove(file)
            print(f"Cleaned up: {file}")
